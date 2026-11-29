# Modul konversi_suhu berisi kumpulan fungsi untuk mengonversi satuan suhu.


# Fungsi untuk mengonversi suhu dari Celsius ke Fahrenheit.
def celsius_ke_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Fungsi untuk mengonversi suhu dari Fahrenheit ke Celsius.
def fahrenheit_ke_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


# Fungsi untuk mengonversi suhu dari Celsius ke Kelvin.
def celsius_ke_kelvin(celsius):
    return celsius + 273.15


# Fungsi untuk mengonversi suhu dari Kelvin ke Celsius.
def kelvin_ke_celsius(kelvin):
    return kelvin - 273.15
