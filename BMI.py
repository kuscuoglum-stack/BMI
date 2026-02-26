import ftplib

from flet import *
import flet as ft


def main(page: ft.Page):
    page.title=" BMI "
    page.theme_mode=ft.ThemeMode.DARK
    page.window_width=200
    page.window_heigth=300
    page.window_resizable=True
    page.padding=20

    def temizle(e):
        kilo_input.value=""
        boyunuz_input.value=""
        veril_alan.value=""
        sonuc_alan.value=""
        page.update()

    

    def hesap(value):
        if value and value.strip() :
            try:
                boy=float(value)
                kilo=float(kilo_input.value)
                
                Bm=kilo/((boy/100)*(boy/100))
                Ver=(25-Bm)*boy*boy/10000
                

                if Bm>=25:
                          sonuc_alan.value=f"Kilolusun, BMI:  {Bm:.2f}"

                          veril_alan.value=f"Vermen gereken kilo: {Ver:.2f}"
                else:
                            sonuc_alan.value=f"Fitsin, BMI: {Bm:.2f}"
                            veril_alan.value=f"Alman Gereken Kilo: {Ver:.2f}"

                kilo_input.value=f"{kilo:.2f}"
                page.update()

            except ValueError:
                    kilo_input.value=f"ERROR!"
                    boyunuz_input.value=f"ERROR!"
                    sonuc_alan.value=f"ERROR!"
                    veril_alan.value=f"ERROR!"

               

            


                

              







    kilo_input=ft.TextField(
        label="Kilo, Kg",
        hint_text="Mevcut kilonuzu giriniz Kg",
        keyboard_type =ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        width=800,
        
        
    )
    boyunuz_input=ft.TextField(
        label="Boy, cm",
        hint_text="Boyunuzu giriniz cm",
        keyboard_type =ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        width=800,
        on_change=lambda e: hesap(e.control.value)
        
    )


    sonuc_alan=ft.TextField(
        label="BMI",
        hint_text="Vücut Kitle İndeksin",
        keyboard_type =ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        width=800,
        on_change=lambda e: hesap(e.control.value)
    )
    veril_alan =ft.TextField(
        label="verilmesi gereken Kg",
        hint_text="Vermen gereken kilo",
        keyboard_type =ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        width=800,
        on_change=lambda e: hesap(e.control.value)
    )


    page.add(
        ft.Column([
            ft.Text(
                "BMI Hesaplayıcı",
                size=25,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER,
                color=ft.Colors.BLUE_700,
            ),
            ft.Divider(height=20),
            kilo_input,
            ft.Divider(height=10),
            boyunuz_input,
            ft.Divider(height=10),
            sonuc_alan,
            ft.Divider(height=10),
            veril_alan,
            ft.Divider(height=20),
            
            
            ft.ElevatedButton(
                "Temizle",
                icon=ft.Icons.CLEAR,
                on_click=temizle,
                style=ft.ButtonStyle(
                    bgcolor=ft.Colors.RED_400,
                    color=ft.Colors.WHITE,
                )
            )
        


        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=0

        )

    
          
    )

         
    

    
    
              
      
if __name__=="__main__":
    ft.app(target=main)

