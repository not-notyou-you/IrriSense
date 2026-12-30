"""Memuat model irigasi dan mengubah prediksi ON/OFF menjadi saran penyiraman."""
from functools import lru_cache
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

MODEL_PATH = Path(__file__).with_name('model_irrigation.pkl')
WET_LEVEL = 70  # di atas batas siram tertinggi yang umum pada data (69)


@lru_cache(maxsize=1)
def load_bundle():
    bundle = joblib.load(MODEL_PATH)
    bundle['model'].n_jobs = 1  # lebih cepat untuk prediksi kecil
    return bundle


def _sweep(bundle, base, column, values):
    """Prediksi status saat satu input diubah dan input lain tetap."""
    grid = pd.DataFrame([base] * len(values), columns=bundle['features'])
    grid[column] = values
    return bundle['model'].predict(grid)


def advise(moisture, temperature, humidity, time, bundle=None):
    """Saran penyiraman. 'peringatan' terisi jika saran model terlihat janggal."""
    bundle = bundle or load_bundle()
    limits = bundle['limits']
    base = dict(zip(bundle['features'], [moisture, temperature, humidity, time]))
    for name, value in base.items():
        low, high = limits[name]
        if not low <= value <= high:
            raise ValueError(f'{name} harus di antara {low} dan {high}')

    result = {'status': 'OFF', 'sisa_detik': None, 'batas_siram': None, 'keterangan': '', 'peringatan': None}

    if _sweep(bundle, base, 'Time', [time])[0] == 1:
        times = np.arange(time + 1, limits['Time'][1] + 1)
        off = times[_sweep(bundle, base, 'Time', times) == 0] if len(times) else times
        result.update(status='ON', keterangan='Sedang disiram')
        if len(off):
            result['sisa_detik'] = int(off[0] - time)
        if moisture >= WET_LEVEL:
            result['peringatan'] = 'Tanah sudah basah, tetapi model tetap menyarankan penyiraman. Periksa manual.'
        return result

    if time > bundle['max_on_time']:
        result['keterangan'] = 'Penyiraman selesai'
        return result

    levels = np.arange(moisture - 1, limits['Soil Moisture'][0] - 1, -1)
    on = levels[_sweep(bundle, base, 'Soil Moisture', levels) == 1] if len(levels) else levels
    if len(on):
        result.update(batas_siram=int(on[0]), keterangan='Siram saat Soil Moisture turun sampai batas')
    else:
        result['keterangan'] = 'Model tidak menyarankan penyiraman pada kondisi ini'
        result['peringatan'] = 'Model tidak akan menyarankan penyiraman walaupun tanah makin kering. Periksa manual.'
    return result
