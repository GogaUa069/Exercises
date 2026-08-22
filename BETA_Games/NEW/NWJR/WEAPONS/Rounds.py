from ammo_category import *


class Round:
    def __init__(self, category, caliber, reach, price):
        self.category = category
        self.caliber = caliber
        self.reach = reach
        self.price = price


eight_four_HEAT =            Round(category=heat,        caliber="84 mm HEAT",                        reach=700,  price=240000.0)
one_two_seven =              Round(category=atgm,        caliber="127 mm",                            reach=2500, price=3000.0)
sixty_six_HEAT =             Round(category=heat,        caliber="66 mm HEAT",                        reach=200,  price=2000.0)
HV =                         Round(category=hv_he,       caliber="40×53 mm HV",                       reach=2200, price=60.0)
LV =                         Round(category=lv_he,       caliber="40×46 mm LV",                       reach=400,  price=40.0)
fifty_BMG =                  Round(category=heavy_ap,    caliber="12.7×99 mm NATO (.50 BMG)",         reach=1800, price=3.5)
twelve_point_seven =         Round(category=heavy_ap,    caliber="12.7×108 mm",                       reach=1800, price=3.0)
action_express =             Round(category=ball,        caliber=".50 AE",                            reach=75,   price=1.5)
twelve_ga =                  Round(category=buckshot,    caliber="12 ga",                             reach=40,   price=1.0)
five_seven_twenty_eight_mm = Round(category=sub_caliber, caliber="5.7×28 mm FN",                      reach=150,  price=0.8)
seven_point_six_two =        Round(category=ball,        caliber="7.62×51 mm NATO (.308 Winchester)", reach=800,  price=0.6)
NATO_ar =                    Round(category=ball,        caliber="5.56×45 mm(.223 Remington)",        reach=500,  price=0.4)
parabellum =                 Round(category=ball,        caliber="9×19 mm (9mm Luger)",               reach=50,   price=0.3)
