from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib


model = joblib.load('model (6).pkl')
scaler = joblib.load('scaler (6).pkl')

griby_app = FastAPI()



# cap_shape_list = ['c', 'f', 'k', 's', 'x']
# cap_surface_list = ['g', 's', 'y']
# cap_color_list = ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
# bruises_list = ['t']
# population_list = ['c', 'n', 's', 'v', 'y']
# habitat_list = ['g', 'l', 'm', 'p', 'u', 'w']
# stalk_surface_below_ring_list = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
# stalk_color_above_ring_list = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
# stalk_color_below_ring_list = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']


class GribysSchema(BaseModel):
    cap_shape:str
    cap_surface:str
    cap_color:str
    bruises:str
    population:str
    habitat:str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_type: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str


@griby_app.post('/predict/', response_model=dict)
async def check_mushrooms(mushrooms: GribysSchema):
    mushrooms_dict = mushrooms.dict()

    cap_shape = mushrooms_dict.pop('cap_shape')
    cap_shape_1_0 = [1 if cap_shape == i else 0 for i in ['c', 'f', 'k', 's', 'x']]

    cap_surface = mushrooms_dict.pop('cap_surface')
    cap_surface_1_0 = [1 if cap_surface == i else 0 for i in ['g', 's', 'y']]

    cap_color = mushrooms_dict.pop('cap_color')
    cap_color_1_0 = [1 if cap_color == i else 0 for i in ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']]

    bruises = mushrooms_dict.pop('bruises')
    bruises_1_0 = [1 if bruises == i else 0 for i in ['t']]

    odor = mushrooms_dict.pop('odor')
    odor_1_0 = [1 if odor == i else 0 for i in ['c', 'f', 'l', 'm', 'n', 'p', 's', 'y']]

    gill_attachment = mushrooms_dict.pop('gill_attachment')
    gill_attachment_1_0 = [1 if gill_attachment == i else 0 for i in ['f']]

    gill_spacing = mushrooms_dict.pop('gill_spacing')
    gill_spacing_1_0 = [1 if gill_spacing == i else 0 for i in ['w']]

    gill_size = mushrooms_dict.pop('gill_size')
    gill_size_1_0 = [1 if gill_size == i else 0 for i in ['n']]

    gill_color = mushrooms_dict.pop('gill_color')
    gill_color_1_0 = [1 if gill_color == i else 0 for i in ['e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y']]

    stalk_shape = mushrooms_dict.pop('stalk_shape')
    stalk_shape_1_0 = [1 if stalk_shape == i else 0 for i in ['t']]

    stalk_root = mushrooms_dict.pop('stalk_root')
    stalk_root_1_0 = [1 if stalk_root == i else 0 for i in ['b', 'c', 'e', 'r']]

    stalk_surface_above_ring = mushrooms_dict.pop('stalk_surface_above_ring')
    stalk_surface_above_ring_1_0 = [1 if stalk_surface_above_ring == i else 0 for i in ['k', 's', 'y']]

    stalk_surface_below_ring = mushrooms_dict.pop('stalk_surface_below_ring')
    stalk_surface_below_ring_1_0 = [1 if stalk_surface_below_ring == i else 0 for i in ['k', 's', 'y']]

    stalk_color_above_ring = mushrooms_dict.pop('stalk_color_above_ring')
    stalk_color_above_ring_1_0 = [1 if stalk_color_above_ring == i else 0 for i in ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']]

    stalk_color_below_ring = mushrooms_dict.pop('stalk_color_below_ring')
    stalk_color_below_ring_1_0 = [1 if stalk_color_below_ring == i else 0 for i in ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']]

    veil_color = mushrooms_dict.pop('veil_color')
    veil_color_1_0 = [1 if veil_color == i else 0 for i in ['o', 'w', 'y']]

    ring_number = mushrooms_dict.pop('ring_number')
    ring_number_1_0 = [1 if ring_number == i else 0 for i in ['o', 't']]

    ring_type = mushrooms_dict.pop('ring_type')
    ring_type_1_0 = [1 if ring_type == i else 0 for i in ['f', 'l', 'n', 'p']]

    spore_print_color = mushrooms_dict.pop('spore_print_color')
    spore_print_color_1_0 = [1 if spore_print_color == i else 0 for i in ['h', 'k', 'n', 'o', 'r', 'u', 'w', 'y']]

    population = mushrooms_dict.pop('population')
    population_1_0 = [1 if population == i else 0 for i in ['c', 'n', 's', 'v', 'y']]

    habitat = mushrooms_dict.pop('habitat')
    habitat_1_0 = [1 if habitat == i else 0 for i in ['g', 'l', 'm', 'p', 'u', 'w']]

    # veil_type убираем (pop без добавления — он не нужен в модели)
    mushrooms_dict.pop('veil_type')

    mushrooms_data = (
            cap_shape_1_0 + cap_surface_1_0 + cap_color_1_0 + bruises_1_0 +
            odor_1_0 + gill_attachment_1_0 + gill_spacing_1_0 + gill_size_1_0 +
            gill_color_1_0 + stalk_shape_1_0 + stalk_root_1_0 +
            stalk_surface_above_ring_1_0 + stalk_surface_below_ring_1_0 +
            stalk_color_above_ring_1_0 + stalk_color_below_ring_1_0 +
            veil_color_1_0 + ring_number_1_0 + ring_type_1_0 +
            spore_print_color_1_0 + population_1_0 + habitat_1_0
    )

    scaled_data = scaler.transform([mushrooms_data])
    pred = model.predict(scaled_data)[0]
    final_pred = 'edible' if pred == 1 else 'poisonous'
    return {'answer': final_pred}


if __name__ == '__main__':
    uvicorn.run(griby_app, host='127.0.0.1', port=8008)