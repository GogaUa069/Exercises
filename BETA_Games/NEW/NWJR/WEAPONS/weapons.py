from BETA_Games.NEW.NWJR.teams import *
from BETA_Games.NEW.NWJR.WEAPONS.manufacturer import *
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
    def __init__(self, team, name, mf, price, reach, distance, amount=3):
        super().__init__(category="grenade", team=team, name=name, manufacturer=mf, price=price)
        self.reach = reach
        self.distance = distance
        self.amount = amount


SCARL =        AssaultRifle(team=HECU,  name="SCAR-L CQC",             mf=FN,            price=..., rounds=30,   magazines=..., caliber=NATO_ar)
M16A4 =        AssaultRifle(team=HECU,  name="M16A4",                  mf=Colt_FN,       price=..., rounds=30,   magazines=..., caliber=NATO_ar)
G36C =         AssaultRifle(team=HECU,  name="G36C",                   mf=H_K,           price=..., rounds=30,   magazines=..., caliber=NATO_ar)
HK416 =        AssaultRifle(team=SWAT,  name="HK416 D10RS",            mf=H_K,           price=..., rounds=30,   magazines=..., caliber=NATO_ar)
DDM4V7 =       AssaultRifle(team=SWAT,  name="DDM4 V7",                mf=DanielDefense, price=..., rounds=32,   magazines=..., caliber=NATO_ar)
MCXVirtus =    AssaultRifle(team=SWAT,  name="MCX Virtus",             mf=SIG,           price=..., rounds=30,   magazines=..., caliber=NATO_ar)


M9A3 =         Pistol(team=HECU,        name="M9A3",                          mf=Beretta,       price=..., rounds=17,   magazines=..., caliber=parabellum)
DesertEagle =  Pistol(team=HECU,        name="Desert Eagle Mark XIX",         mf=IWI,           price=..., rounds=7,    magazines=..., caliber=action_express)
FSMk2 =        Pistol(team=HECU,        name="Five-SeveN Mk2",                mf=FN,            price=..., rounds=20,   magazines=..., caliber=five_seven_twenty_eight_mm)
P226 =         Pistol(team=SWAT,        name="P226",                          mf=SIG,           price=..., rounds=20,   magazines=..., caliber=parabellum)
Glock17 =      Pistol(team=SWAT,        name="Glock 17 Gen5",                 mf=Glock,         price=..., rounds=17,   magazines=..., caliber=parabellum)
USPCompact =   Pistol(team=SWAT,        name="USP Compact",                   mf=H_K,           price=..., rounds=13,   magazines=..., caliber=parabellum)


M40A1 =        SniperRifle(team=HECU,   name="M40A1",                    mf=Remington,     price=..., rounds=5,    magazines=..., caliber=...)
Hecate2 =      SniperRifle(team=HECU,   name="Hecate II",                mf=PGM,           price=..., rounds=7,    magazines=..., caliber=...)
Scout =        SniperRifle(team=HECU,   name="Scout",                    mf=Steyr,         price=..., rounds=10,   magazines=..., caliber=...)
Remington700 = SniperRifle(team=SWAT,   name="Remington 700",            mf=Remington,     price=..., rounds=5,    magazines=..., caliber=...)
AXMC =         SniperRifle(team=SWAT,   name="AXMC",                     mf=AI,            price=..., rounds=10,   magazines=..., caliber=...)
MRAD =         SniperRifle(team=SWAT,   name="MRAD",                     mf=BF,            price=..., rounds=10,   magazines=..., caliber=...)


M134 =         Heavy(team=HECU,         name="M134 Minigun",                   mf=GE,            price=..., rounds=3000, magazines=..., caliber=seven_point_six_two)
NSV =          Heavy(team=HECU,         name="NSV 12.7mm HMG",                 mf=NSV,           price=..., rounds=150,  magazines=..., caliber=twelve_point_seven)
M2HB =         Heavy(team=SWAT,         name="Browning M2HB",                  mf=USA,           price=..., rounds=100,  magazines=..., caliber=fifty_BMG)
DShK =         Heavy(team=SWAT,         name="DShK 12.7mm HMG",                mf=DS,            price=..., rounds=50,   magazines=..., caliber=twelve_point_seven)


M72 =          Launcher(team=HECU,    name="M72 LAW",                     mf=Nammo,         price=..., rounds=1,    magazines=..., caliber=...)
FGM148 =       Launcher(team=HECU,    name="FGM-148 Javelin",             mf=Raytheon,      price=..., rounds=1,    magazines=..., caliber=...)
M4 =           Launcher(team=HECU,    name="Carl Gustaf M4",              mf=SBD,           price=..., rounds=1,    magazines=..., caliber=...)
AT4 =          Launcher(team=SWAT,    name="AT4",                         mf=SBD,           price=..., rounds=84,   magazines=..., caliber=...)
M320 =         Launcher(team=SWAT,    name="M320 Grenade Launcher",       mf=H_K,           price=..., rounds=1,    magazines=..., caliber=...)
Mk19 =         Launcher(team=SWAT,    name="Mk19 Mod 3 Grenade Launcher", mf=GD,            price=..., rounds=48,   magazines=..., caliber=...)


SPAS12 =       Shotgun(team=HECU,  name="SPAS-12",                      mf=Franchi,       price=..., rounds=8,  shot_radius=..., caliber=...)
SXP =          Shotgun(team=HECU,  name="SXP Defender",                 mf=Winchester,    price=..., rounds=8,  shot_radius=..., caliber=...)
Mossberg590 =  Shotgun(team=HECU,  name="590A1",                        mf=Mossberg,      price=..., rounds=9,  shot_radius=..., caliber=...)
M4Super90 =    Shotgun(team=SWAT,  name="M4 Super 90",                  mf=Benelli,       price=..., rounds=6,  shot_radius=..., caliber=...)
A300Patrol =   Shotgun(team=SWAT,  name="A300 Patrol",                  mf=Beretta,       price=..., rounds=8,  shot_radius=..., caliber=...)
Remington870 = Shotgun(team=SWAT,  name="870 Police Magnum",            mf=Remington,     price=..., rounds=12, shot_radius=..., caliber=...)


USMC =         Knife(team=HECU,   name="USMC Fighting Knife",            mf=KA_BAR,        price=..., reach=...)
M9Bayonet =    Knife(team=HECU,   name="M9 Bayonet",                     mf=Ontario,       price=..., reach=...)
RAT7 =         Knife(team=HECU,   name="RAT-7",                          mf=Ontario,       price=..., reach=...)
LMF2 =         Knife(team=SWAT,   name="LMF II infantry",                mf=Gerber,        price=..., reach=...)
SealPupElite = Knife(team=SWAT,   name="Seal Pup Elite",                 mf=SOG,           price=..., reach=...)
Commander =    Knife(team=SWAT,   name="Commander",                      mf=Emerson,       price=..., reach=...)


M61 =          Grenade(team=HECU, name="M61 Fragmentation Grenade",    mf=USA,           price=..., reach=..., distance=...)
M18 =          Grenade(team=HECU, name="AN/M18 Smoke Grenade",         mf=USA,           price=..., reach=..., distance=...)
MK2 =          Grenade(team=HECU, name="MK2 Fragmentation Grenade",    mf=USA,           price=..., reach=..., distance=...)
M67 =          Grenade(team=SWAT, name="M67 Fragmentation Grenade",    mf=USA,           price=..., reach=..., distance=...)
M84 =          Grenade(team=SWAT, name="M84 Stun Grenade",             mf=USA,           price=..., reach=..., distance=...)
M26 =          Grenade(team=SWAT, name="M26 Fragmentation Grenade",    mf=USA,           price=..., reach=..., distance=...)
