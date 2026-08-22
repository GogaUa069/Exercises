from BETA_Games.NEW.NWJR.teams import *
from BETA_Games.NEW.NWJR.WEAPONS.weapon_manufacturer import *
from BETA_Games.NEW.NWJR.WEAPONS.Rounds import *


class Weapon:
    def __init__(self, category, team, name, manufacturer, price):
        self.category = category
        self.team = team
        self.name = name
        self.manufacturer = manufacturer
        self.price = price


class AssaultRifle(Weapon):
    def __init__(self, team, name, mf, price, rounds, magazines, caliber):
        super().__init__(category="assault rifle", team=team, name=name, manufacturer=mf, price=price)
        self.rounds = rounds
        self.magazines = magazines
        self.caliber = caliber


class Pistol(Weapon):
    def __init__(self, team, name, mf, price, rounds, magazines, caliber):
        super().__init__(category="pistol", team=team, name=name, manufacturer=mf, price=price)
        self.rounds = rounds
        self.magazines = magazines
        self.caliber = caliber


class SniperRifle(Weapon):
    def __init__(self, team, name, mf, price, rounds, magazines, caliber):
        super().__init__(category="sniper rifle", team=team, name=name, manufacturer=mf, price=price)
        self.rounds = rounds
        self.magazines = magazines
        self.caliber = caliber


class Heavy(Weapon):
    def __init__(self, team, name, mf, price, rounds, magazines, caliber):
        super().__init__(category="heavy", team=team, name=name, manufacturer=mf, price=price)
        self.rounds = rounds
        self.magazines = magazines
        self.caliber = caliber


class Launcher(Weapon):
    def __init__(self, team, name, mf, price, rounds, magazines, caliber):
        super().__init__(category="launcher", team=team, name=name, manufacturer=mf, price=price)
        self.rounds = rounds
        self.magazines = magazines
        self.caliber = caliber


class Shotgun(Weapon):
    def __init__(self, team, name, mf, price, rounds, shot_radius, caliber):
        super().__init__(category="shotgun", team=team, name=name, manufacturer=mf, price=price)
        self.rounds = rounds
        self.max_rounds = self.rounds * 3
        self.shot_radius = shot_radius
        self.caliber = caliber


class Knife(Weapon):
    def __init__(self, team, name, mf, reach, price):
        super().__init__(category="knife", team=team, name=name, manufacturer=mf, price=price)
        self.reach = reach


class Grenade(Weapon):
    def __init__(self, team, name, mf, price, reach, max_distance, max_amount=3):
        super().__init__(category="grenade", team=team, name=name, manufacturer=mf, price=price)
        self.reach = reach
        self.max_distance = max_distance
        self.max_amount = max_amount


SCARL =        AssaultRifle(team=HECU, name="SCAR-L CQC",  mf=FN,            price=2500, rounds=30, magazines=7, caliber=NATO_ar)
M16A4 =        AssaultRifle(team=HECU, name="M16A4",       mf=Colt_FN,       price=1000, rounds=30, magazines=7, caliber=NATO_ar)
G36C =         AssaultRifle(team=HECU, name="G36C",        mf=H_K,           price=1500, rounds=30, magazines=7, caliber=NATO_ar)
HK416 =        AssaultRifle(team=SWAT, name="HK416 D10RS", mf=H_K,           price=3000, rounds=30, magazines=7, caliber=NATO_ar)
DDM4V7 =       AssaultRifle(team=SWAT, name="DDM4 V7",     mf=DanielDefense, price=2000, rounds=32, magazines=7, caliber=NATO_ar)
MCXVirtus =    AssaultRifle(team=SWAT, name="MCX Virtus",  mf=SIG,           price=2500, rounds=30, magazines=7, caliber=NATO_ar)


M9A3 =         Pistol(team=HECU, name="M9A3",                  mf=Beretta, price=600,  rounds=17, magazines=3, caliber=parabellum)
DesertEagle =  Pistol(team=HECU, name="Desert Eagle Mark XIX", mf=IWI,     price=1500, rounds=7,  magazines=3, caliber=action_express)
FSMk2 =        Pistol(team=HECU, name="Five-SeveN Mk2",        mf=FN,      price=1200, rounds=20, magazines=3, caliber=five_seven_twenty_eight_mm)
P226 =         Pistol(team=SWAT, name="P226",                  mf=SIG,     price=900,  rounds=20, magazines=3, caliber=parabellum)
Glock17 =      Pistol(team=SWAT, name="Glock 17 Gen5",         mf=Glock,   price=600,  rounds=17, magazines=3, caliber=parabellum)
USPCompact =   Pistol(team=SWAT, name="USP Compact",           mf=H_K,     price=900,  rounds=13, magazines=3, caliber=parabellum)


M40A1 =        SniperRifle(team=HECU, name="M40A1",         mf=Remington, price=5000,  rounds=5,  magazines=5, caliber=seven_point_six_two)
Hecate2 =      SniperRifle(team=HECU, name="Hecate II",     mf=PGM,       price=12000, rounds=7,  magazines=5, caliber=fifty_BMG)
Scout =        SniperRifle(team=HECU, name="Scout",         mf=Steyr,     price=2000,  rounds=10, magazines=5, caliber=seven_point_six_two)
Remington700 = SniperRifle(team=SWAT, name="Remington 700", mf=Remington, price=1000,  rounds=5,  magazines=5, caliber=seven_point_six_two)
AXMC =         SniperRifle(team=SWAT, name="AXMC",          mf=AI,        price=9000,  rounds=10, magazines=5, caliber=seven_point_six_two)
MRAD =         SniperRifle(team=SWAT, name="MRAD",          mf=BF,        price=7000,  rounds=10, magazines=5, caliber=seven_point_six_two)


M134 =         Heavy(team=HECU, name="M134 Minigun",    mf=GE,  price=60000, rounds=3000, magazines=1, caliber=seven_point_six_two)
NSV =          Heavy(team=HECU, name="NSV 12.7mm HMG",  mf=NSV, price=20000, rounds=150,  magazines=1, caliber=twelve_point_seven)
M2HB =         Heavy(team=SWAT, name="Browning M2HB",   mf=USA, price=12000, rounds=100,  magazines=1, caliber=fifty_BMG)
DShK =         Heavy(team=SWAT, name="DShK 12.7mm HMG", mf=DS,  price=15000, rounds=50,   magazines=1, caliber=twelve_point_seven)


M72 =          Launcher(team=HECU, name="M72 LAW",                     mf=Nammo,    price=3000,   rounds=1,  magazines=1,  caliber=sixty_six_HEAT)
FGM148 =       Launcher(team=HECU, name="FGM-148 Javelin",             mf=Raytheon, price=125000, rounds=1,  magazines=2,  caliber=one_two_seven)
M4 =           Launcher(team=HECU, name="Carl Gustaf M4",              mf=SBD,      price=25000,  rounds=1,  magazines=6,  caliber=eight_four_HEAT)
AT4 =          Launcher(team=SWAT, name="AT4",                         mf=SBD,      price=2000,   rounds=1,  magazines=1,  caliber=eight_four_HEAT)
M320 =         Launcher(team=SWAT, name="M320 Grenade Launcher",       mf=H_K,      price=4000,   rounds=1,  magazines=12, caliber=LV)
Mk19 =         Launcher(team=SWAT, name="Mk19 Mod 3 Grenade Launcher", mf=GD,       price=20000,  rounds=48, magazines=4,  caliber=HV)


SPAS12 =       Shotgun(team=HECU, name="SPAS-12",           mf=Franchi,    price=2000, rounds=8,  shot_radius=0.3, caliber=twelve_ga)
SXP =          Shotgun(team=HECU, name="SXP Defender",      mf=Winchester, price=400,  rounds=8,  shot_radius=0.3, caliber=twelve_ga)
Mossberg590 =  Shotgun(team=HECU, name="590A1",             mf=Mossberg,   price=700,  rounds=9,  shot_radius=0.3, caliber=twelve_ga)
M4Super90 =    Shotgun(team=SWAT, name="M4 Super 90",       mf=Benelli,    price=2000, rounds=6,  shot_radius=0.3, caliber=twelve_ga)
A300Patrol =   Shotgun(team=SWAT, name="A300 Patrol",       mf=Beretta,    price=1000, rounds=8,  shot_radius=0.3, caliber=twelve_ga)
Remington870 = Shotgun(team=SWAT, name="870 Police Magnum", mf=Remington,  price=600,  rounds=12, shot_radius=0.3, caliber=twelve_ga)


USMC =         Knife(team=HECU, name="USMC Fighting Knife", mf=KA_BAR,  price=100, reach=0.4)
M9Bayonet =    Knife(team=HECU, name="M9 Bayonet",          mf=Ontario, price=200, reach=0.4)
RAT7 =         Knife(team=HECU, name="RAT-7",               mf=Ontario, price=150, reach=0.4)
LMF2 =         Knife(team=SWAT, name="LMF II infantry",     mf=Gerber,  price=150, reach=0.3)
SealPupElite = Knife(team=SWAT, name="Seal Pup Elite",      mf=SOG,     price=100, reach=0.4)
Commander =    Knife(team=SWAT, name="Commander",           mf=Emerson, price=150, reach=0.4)


M61 =          Grenade(team=HECU, name="M61 Fragmentation Grenade", mf=USA, price=60, reach=0.4, max_distance=35)
M18 =          Grenade(team=HECU, name="AN/M18 Smoke Grenade",      mf=USA, price=45, reach=0.4, max_distance=30)
MK2 =          Grenade(team=HECU, name="MK2 Fragmentation Grenade", mf=USA, price=60, reach=0.4, max_distance=30)
M67 =          Grenade(team=SWAT, name="M67 Fragmentation Grenade", mf=USA, price=60, reach=0.4, max_distance=40)
M84 =          Grenade(team=SWAT, name="M84 Stun Grenade",          mf=USA, price=45, reach=0.4, max_distance=40)
M26 =          Grenade(team=SWAT, name="M26 Fragmentation Grenade", mf=USA, price=60, reach=0.4, max_distance=40)
