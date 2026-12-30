import base64
import time as clock
from pathlib import Path

import streamlit as st

from predictor import advise, load_bundle

ASSETS = Path(__file__).with_name('assets')

st.set_page_config(page_title='IrriSense', page_icon=str(ASSETS / 'favicon.svg'), layout='wide')


@st.cache_data
def load_css():
    jungle = base64.b64encode((ASSETS / 'jungle.jpeg').read_bytes()).decode()
    css = (ASSETS / 'style.css').read_text(encoding='utf-8')
    return css.replace('__JUNGLE__', f'data:image/jpeg;base64,{jungle}')


def render(html):
    # st.html membuang <style> dan SVG, jadi dipakai st.markdown
    st.markdown(html, unsafe_allow_html=True)


def icon(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


ICONS = {
    'drop': icon('<path d="M12 3s-6.5 7-6.5 11.5a6.5 6.5 0 0 0 13 0C18.5 10 12 3 12 3Z"/><path d="M9 15a3 3 0 0 0 3 3"/>'),
    'temperature': icon('<path d="M14 14.2V5a2 2 0 1 0-4 0v9.2a4 4 0 1 0 4 0Z"/><path d="M12 9v8"/>'),
    'layers': icon('<path d="M3 7c3-2 6 2 9 0s6-2 9 0M3 13c3-2 6 2 9 0s6-2 9 0M3 19c3-2 6 2 9 0s6-2 9 0"/>'),
    'time': icon('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9.5 2h5"/>'),
    'off': icon('<circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/>'),
    'warning': icon('<path d="M12 4 2.8 19.5h18.4L12 4Z"/><path d="M12 10v4.5M12 17.2v.1"/>'),
}
PLANT = ('<svg class="plant" viewBox="0 0 54 44" aria-hidden="true"><path d="M27 44V18" stroke="#9fd36b" stroke-width="3"/>'
         '<path d="M27 28C12 28 7 18 6 8c13 0 21 7 21 20Z" fill="#9fd36b"/><path d="M27 22c0-13 8-19 21-20-1 12-8 20-21 20Z" fill="#7dba4c"/></svg>')
STONES = ('<svg class="stones" preserveAspectRatio="xMidYMid slice" viewBox="0 0 400 250" aria-hidden="true"><g fill="#fff" opacity=".13">'
          '<ellipse cx="46" cy="52" rx="11" ry="6"/><ellipse cx="150" cy="92" rx="8" ry="5"/><ellipse cx="262" cy="44" rx="13" ry="7"/>'
          '<ellipse cx="338" cy="118" rx="9" ry="6"/><ellipse cx="88" cy="160" rx="13" ry="7"/><ellipse cx="216" cy="176" rx="10" ry="5"/>'
          '<ellipse cx="318" cy="212" rx="14" ry="7"/><ellipse cx="140" cy="226" rx="8" ry="4"/></g></svg>')

# kolom data: (key, label, ikon, nilai awal)
INPUTS = {
    'Soil Moisture': ('moisture', 'Soil Moisture', 'drop', 75),
    'Temperature': ('temperature', 'Temperature', 'temperature', 30),
    'Soil Humidity': ('humidity', 'Soil Humidity', 'layers', 40),
    'Time': ('time', 'Time (detik, asumsi)', 'time', 20),
}


def copy_state(source, target):
    st.session_state[target] = st.session_state[source]


def number_row(column):
    """Slider dan kotak angka yang nilainya selalu sama."""
    key, label, icon_name, default = INPUTS[column]
    low, high = load_bundle()['limits'][column]
    slider, box = f'{key}_slider', f'{key}_box'
    st.session_state.setdefault(slider, default)
    st.session_state.setdefault(box, default)
    render(f'<div class="field">{ICONS[icon_name]}{label}<small>{low} sampai {high}</small></div>')
    left, right = st.columns([3, 1.3], vertical_alignment='center')
    left.slider(label, low, high, key=slider, label_visibility='collapsed', on_change=copy_state, args=(slider, box))
    right.number_input(label, low, high, key=box, label_visibility='collapsed', on_change=copy_state, args=(box, slider))
    return st.session_state[slider]


def count(value, animate=True):
    """Angka yang menghitung naik; teks aslinya tetap terbaca pembaca layar."""
    return f'<span class="sr">{value}</span><span class="count{"" if animate else " still"}" style="--to:{value}" aria-hidden="true"></span>'


def soil_profile(moisture, limit, watering):
    top = load_bundle()['limits']['Soil Moisture'][1]
    # skala diberi ruang di atas dan bawah supaya label tidak terpotong
    height = lambda value: 6 + value / top * 86
    drops = ''.join(f'<i class="drop" style="left:{x}%;animation-delay:-{d}s"></i>'
                    for x, d in ((12, .1), (24, .7), (36, .4), (64, .9), (76, .3), (88, .6))) if watering else ''
    line = (f'<div class="limit-line" style="bottom:{height(limit):.1f}%"></div>'
            f'<div class="mark limit" style="bottom:{height(limit):.1f}%">Siram di {limit}</div>') if limit is not None else ''
    return (f'<div class="soil">{PLANT}{drops}<div class="wet" style="height:{height(moisture):.1f}%"></div>{STONES}{line}'
            f'<div class="mark now" style="bottom:{height(moisture):.1f}%">Sekarang {moisture}</div></div>')


def result_html(result, moisture, time, animate=True):
    seconds, limit = result['sisa_detik'], result['batas_siram']
    watering, timeline = result['status'] == 'ON', ''
    if watering:
        status = f'{ICONS["drop"]}Pompa ON'
        answer = f'{count(seconds, animate)} detik lagi' if seconds is not None else 'Sedang disiram'
        detail = 'Perkiraan sisa waktu sampai pompa berhenti.'
        if seconds is not None:
            stop = time + seconds
            timeline = (f'<div class="timeline"><div class="bar"><i style="width:{time / stop * 100:.1f}%"></i></div>'
                        f'<div><span>Berjalan {time} detik</span><span>Berhenti di {stop}</span></div></div>')
    else:
        status = f'{ICONS["off"]}Pompa OFF'
        if limit is not None:
            answer = f'Tunggu turun {count(moisture - limit, animate)} poin'
            detail = f'Siram saat Soil Moisture mencapai {limit}. Sekarang masih {moisture}.'
        elif result['peringatan']:
            answer, detail = 'Tidak perlu disiram', result['keterangan'] + '.'
        else:
            answer, detail = result['keterangan'], 'Time sudah melewati batas akhir penyiraman.'
    warning = f'<div class="warn" role="note">{ICONS["warning"]}<span>{result["peringatan"]}</span></div>' if result['peringatan'] else ''
    accent = 'var(--leaf)' if watering else 'var(--amber)'
    return (f'<div style="--accent:{accent}"><div class="status">{status}</div><div class="answer">{answer}</div>'
            f'<p class="detail">{detail}</p>{soil_profile(moisture, limit, watering)}{timeline}{warning}</div>')


render(f'<style>{load_css()}</style>')
logo = (ASSETS / 'favicon.svg').read_text(encoding='utf-8')
render(f'<div class="brand">{logo}<div><div class="name" role="heading" aria-level="1">IrriSense</div><p>Kapan mulai menyiram, dan kapan berhenti.</p></div></div>')

cached_advise = st.cache_data(max_entries=500, show_spinner=False)(advise)


def show_manual(values):
    shown = st.session_state.get('predicted')
    if shown is None:
        render('<div class="answer">Belum ada prediksi</div><p class="detail">Atur kondisi, lalu tekan Prediksi.</p>'
               + soil_profile(values[0], None, False))
        return
    if shown != values:
        render('<p class="stale">Kondisi sudah diubah. Tekan Prediksi untuk memperbarui hasil.</p>')
    render(result_html(cached_advise(*shown), shown[0], shown[3]))


def show_auto(values):
    """Hasil mengikuti slider; saat pompa ON, sisa detik menghitung mundur."""
    if st.session_state.get('auto_values') != values:
        st.session_state.auto_values, st.session_state.auto_start = values, clock.time()
    moisture, temperature, humidity, start = values
    total = cached_advise(*values)['sisa_detik'] or 0

    def elapsed():
        return min(int(clock.time() - st.session_state.auto_start), total)

    running = elapsed() < total

    @st.fragment(run_every=1 if running else None)
    def live():
        passed = elapsed()
        now = start + passed
        render(result_html(cached_advise(moisture, temperature, humidity, now), moisture, now, animate=passed == 0))
        if running and passed >= total:
            st.rerun()  # pompa berhenti, hitung mundur dimatikan

    live()


left, right = st.columns([1, 1.15], gap='medium')
with left, st.container(key='inputs'):
    render('<div class="panel-title" role="heading" aria-level="2">Kondisi saat ini</div>')
    mode = st.radio('Mode prediksi', ['Manual', 'Otomatis'], key='mode', horizontal=True,
                    help='Manual: tekan tombol Prediksi. Otomatis: hasil mengikuti slider dan sisa detik menghitung mundur.')
    values = [number_row(column) for column in INPUTS]
    if mode == 'Manual' and st.button('Prediksi', key='predict', type='primary', width='stretch'):
        st.session_state.predicted = values
    if mode == 'Manual':
        st.session_state.pop('auto_values', None)
with right, st.container(key='result'):
    if mode == 'Manual':
        show_manual(values)
    else:
        show_auto(values)

render('<p class="foot">Demo dengan model Random Forest dan '
        '<a href="https://www.kaggle.com/datasets/nelakurthisudheer/dataset-for-predicting-watering-the-plants" target="_blank">dataset TARP</a>. '
        'Belum diuji di lahan nyata, jadi jangan dipakai sebagai satu-satunya acuan irigasi.</p>')
