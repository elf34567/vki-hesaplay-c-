import streamlit as s

s.set_page_config(
    page_title = "Vücut Kitle İndeksi Hesaplayıcı",
    page_icon = "💚",
    layout = "centered"
)

s.title("Vücut Kitle İndeksi Hesaplayıcı")
weight = s.number_input("Kilonuzu giriniz(kg):")
height = s.number_input("Boyunuzu giriniz(m):")

if  s.button("Hesapla"):
    vki = weight/(height**2)
    if  vki < 18.5 :
        s.warning("Zayıf")
    elif  18.5 <= vki <= 24.9:
          s.success("Normal Kilolu")
    else:
         s.error("Fazla Kilolu")
