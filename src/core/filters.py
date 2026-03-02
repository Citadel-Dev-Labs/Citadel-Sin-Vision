FILTERS = {
    "cinematic": {
        "color_grade": "teal_and_orange",
        "lens_distortion": "anamorphic",
        "grain": "35mm"
    },
    "cyber": {
        "color_grade": "neon_magenta",
        "glow": "intense",
        "chromatic_aberration": 0.5
    },
    "classic": {
        "color_grade": "warm_vintage",
        "vignette": 0.3,
        "contrast": "soft"
    },
    "luxury": {
        "color_grade": "clean_white",
        "sharpness": 1.2,
        "bloom": 0.1
    }
}

def get_filter_params(filter_name: str):
    return FILTERS.get(filter_name, {})
