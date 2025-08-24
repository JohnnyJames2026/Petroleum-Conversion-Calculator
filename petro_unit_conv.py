# ------------------------
# Multiplicative conversion factors
# ------------------------
conversion_factors = {
    "pressure": {
        "psi_to_pa": 6894.76,
        "psi_to_kpa": 6.89476,
        "psi_to_bar": 0.0689476,
        "bar_to_psi": 14.5038,
        "kpa_to_psi": 0.145038,
        "pa_to_psi": 0.000145038
    },
    "volume": {
        "bbl_to_m3": 0.158987,
        "m3_to_bbl": 6.28981,
        "gallon_to_liter": 3.78541,
        "liter_to_gallon": 0.264172,
        "bbl_to_gallon": 42,
        "gallon_to_bbl": 0.0238095
    },
    "flow_rate": {
        "bopd_to_m3_per_day": 0.158987,
        "m3_per_day_to_bopd": 6.28981,
        "bopd_to_m3_per_hour": 0.158987 / 24,
        "m3_per_hour_to_bopd": 1 / (0.158987 / 24)
    },
    "density_mass": {
        "lb_per_ft3_to_kg_per_m3": 16.0185,
        "kg_per_m3_to_lb_per_ft3": 0.06242796,
        "g_per_cm3_to_kg_per_m3": 1000,
        "kg_per_m3_to_g_per_cm3": 0.001,
        "g_per_cm3_to_lb_per_ft3": 62.42796,
        "lb_per_ft3_to_g_per_cm3": 0.0160185
    },
    "length": {
        "ft_to_m": 0.3048,
        "m_to_ft": 3.28084,
        "in_to_cm": 2.54,
        "cm_to_in": 0.393701
    },
    "energy": {
        "btu_to_joule": 1055.06,
        "joule_to_btu": 0.000947817,
        "kwh_to_joule": 3.6e6,
        "joule_to_kwh": 2.7778e-7
    },
    "permeability": {
        "darcy_to_mD": 1000,
        "mD_to_darcy": 0.001,
        "darcy_to_nD": 1e9,
        "nD_to_darcy": 1e-9,
        "mD_to_nD": 1e6,
        "nD_to_mD": 1e-6
    }
}


# ------------------------
# Temperature conversions (functions required)
# ------------------------
def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

def c_to_k(c):
    return c + 273.15

def k_to_c(k):
    return k - 273.15

def f_to_k(f):
    return (f - 32) * 5/9 + 273.15

def k_to_f(k):
    return (k - 273.15) * 9/5 + 32

temperature_conversions = {
    "c_to_f": c_to_f,
    "f_to_c": f_to_c,
    "c_to_k": c_to_k,
    "k_to_c": k_to_c,
    "f_to_k": f_to_k,
    "k_to_f": k_to_f
}

# ------------------------
# API gravity and specific gravity conversions
# ------------------------
def api_to_sg(api):
    return 141.5 / (api + 131.5)

def sg_to_api(sg):
    return (141.5 / sg) - 131.5

gravity_conversions = {
    "api_to_sg": api_to_sg,
    "sg_to_api": sg_to_api
}
