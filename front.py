import streamlit as st
import requests


st.title('Griby')


api_url = 'http://127.0.0.1:8008/predict/'


cap_shape = st.text_input('cap_shape')
cap_surface = st.text_input('cap_surface')
cap_color = st.text_input('cap_color')
bruises = st.text_input('bruises')
odor = st.text_input('odor')

gill_attachment = st.text_input('gill_attachment')
gill_spacing = st.text_input('gill_spacing')
gill_size = st.text_input('gill_size')
gill_color = st.text_input('gill_color')

stalk_shape = st.text_input('stalk_shape')
stalk_root = st.text_input('stalk_root')
stalk_surface_above_ring = st.text_input('stalk_surface_above_ring')
stalk_surface_below_ring = st.text_input('stalk_surface_below_ring')

stalk_color_above_ring = st.text_input('stalk_color_above_ring')
stalk_color_below_ring = st.text_input('stalk_color_below_ring')

veil_type = st.text_input('veil_type')
veil_color = st.text_input('veil_color')

ring_number = st.text_input('ring_number')
ring_type = st.text_input('ring_type')

spore_print_color = st.text_input('spore_print_color')

population = st.text_input('population')
habitat = st.text_input('habitat')


griby_data = {
    "cap_shape": cap_shape,
    "cap_surface": cap_surface,
    "cap_color": cap_color,
    "bruises": bruises,
    "odor": odor,

    "gill_attachment": gill_attachment,
    "gill_spacing": gill_spacing,
    "gill_size": gill_size,
    "gill_color": gill_color,

    "stalk_shape": stalk_shape,
    "stalk_root": stalk_root,
    "stalk_surface_above_ring": stalk_surface_above_ring,
    "stalk_surface_below_ring": stalk_surface_below_ring,

    "stalk_color_above_ring": stalk_color_above_ring,
    "stalk_color_below_ring": stalk_color_below_ring,

    "veil_type": veil_type,
    "veil_color": veil_color,

    "ring_number": ring_number,
    "ring_type": ring_type,

    "spore_print_color": spore_print_color,

    "population": population,
    "habitat": habitat
}


if st.button('check'):
    try:
        answer = requests.post(api_url, json=griby_data, timeout=10)
        if answer.status_code == 200:
           result = answer.json()
           st.success(f'Резултат: {result.get('answer')}')
        else:
           st.error(f'Ошибка в коде: {answer.status_code}')

    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API: ')


