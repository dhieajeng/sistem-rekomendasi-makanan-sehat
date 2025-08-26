import pandas as pd

def hitung_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    return weight_kg / (height_m ** 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Kurus"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Kelebihan Berat Badan"
    elif 30 <= bmi < 35:
        return "Obesitas"
    else:
        return "Obesitas Ekstrem"

def kalori_harian(bmi, weight_kg, gender, age, activity_level, height_cm):
    if gender.lower() == 'pria':
        bmr = 10 * weight_kg + 6.25 * (height_cm) - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * (height_cm) - 5 * age - 161

    activity_factors = {
        'sangat_sedikit': 1.2,
        'sedikit': 1.375,
        'sedang': 1.55,
        'aktif': 1.725,
        'sangat_aktif': 1.9
    }

    return bmr * activity_factors[activity_level]

def alokasi_kalori(harian, alokasi_custom=None):
    """
    Fungsi untuk mengalokasikan kalori harian ke waktu makan.
    Jika alokasi_custom tidak diberikan, gunakan alokasi default.
    """
    if alokasi_custom is None:
        return {
            'Breakfast': harian * 0.25,
            'Lunch': harian * 0.35,
            'Dinner': harian * 0.30,
            'Snack': harian * 0.10
        }
    else:
        return {
            'Breakfast': harian * (alokasi_custom['Breakfast'] / 100),
            'Lunch': harian * (alokasi_custom['Lunch'] / 100),
            'Dinner': harian * (alokasi_custom['Dinner'] / 100),
            'Snack': harian * (alokasi_custom['Snack'] / 100)
        }

def validasi_alokasi_kalori(alokasi):
    """
    Memvalidasi apakah total alokasi kalori = 100%
    """
    total = sum(alokasi.values())
    return abs(total - 100) < 0.01  # Toleransi 0.01% untuk floating point

def get_recommendations(df, meal_type, kalori_batas, alergi=None, kategori_dihindari=None):
    filtered_df = df[df['Meal_Type'].str.lower() == meal_type.lower()].copy()

    if alergi:
        for allergen in alergi:
            filtered_df = filtered_df[~filtered_df['Allergens'].str.contains(allergen, case=False, na=True)]

    if kategori_dihindari:
        filtered_df = filtered_df[~filtered_df['Category'].isin(kategori_dihindari)]

    filtered_df = filtered_df.sort_values('Protein (g)', ascending=False)

    recommendations = []
    used_foods = set()

    for _ in range(3):
        combo = []
        current_calories = 0

        for _, food in filtered_df.iterrows():
            if len(combo) >= 3:
                break

            if food['Food_Item'] not in used_foods:
                if current_calories + food['Calories (kcal)'] <= kalori_batas:
                    combo.append(food)
                    current_calories += food['Calories (kcal)']
                    used_foods.add(food['Food_Item'])

        if combo:
            recommendations.append(combo)

    result_rows = []
    for combo in recommendations:
        total_calories = sum(food['Calories (kcal)'] for food in combo)
        total_protein = sum(food['Protein (g)'] for food in combo)
        total_carbs = sum(food['Carbohydrates (g)'] for food in combo)
        total_fat = sum(food['Fat (g)'] for food in combo)

        food_details = []
        for food in combo:
            detail = f"{food['Food_Item']} ({food['Calories (kcal)']:.0f} kkal, P:{food['Protein (g)']:.1f}g, C:{food['Carbohydrates (g)']:.1f}g, F:{food['Fat (g)']:.1f}g)"
            food_details.append(detail)

        result_rows.append({
            'Food_Item': ' + '.join(food['Food_Item'] for food in combo),
            'Food_Details': food_details,
            'Calories (kcal)': total_calories,
            'Protein (g)': total_protein,
            'Carbohydrates (g)': total_carbs,
            'Fat (g)': total_fat
        })

    return pd.DataFrame(result_rows) 