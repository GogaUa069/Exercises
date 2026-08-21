from BETA_Games.NEW.NWJR.teams import *
from BETA_Games.NEW.NWJR.WEAPONS.manufacturer import *


class Weapon:
    def __init__(self, category, team, name, manufacturer):
        self.category = category
        self.team = team
        self.name = name
        self.manufacturer = manufacturer


class AssaultRifle(Weapon):
    def __init__(self, team, name, mf, rounds, magazines):
        super().__init__(category="assault rifle", team=team, name=name, manufacturer=mf)
        self.rounds = rounds
        self.magazines = magazines


class Pistol(Weapon):
    def __init__(self, team, name, mf, rounds, magazines):
        super().__init__(category="pistol", team=team, name=name, manufacturer=mf)
        self.rounds = rounds
        self.magazines = magazines


class Knife(Weapon):
    def __init__(self, team, name, mf):
        super().__init__(category="knife", team=team, name=name, manufacturer=mf)


class Grenade(Weapon):
    def __init__(self, team, name, mf, amount=3):
        super().__init__(category="grenade", team=team, name=name, manufacturer=mf)
        self.amount = amount


class Heavy(Weapon):
    def __init__(self, team, name, mf, rounds, magazines):
        super().__init__(category="heavy", team=team, name=name, manufacturer=mf)
        self.rounds = rounds
        self.magazines = magazines


class Launcher(Weapon):
    def __init__(self, team, name, mf, rounds, magazines):
        super().__init__(category="launcher", team=team, name=name, manufacturer=mf)
        self.rounds = rounds
        self.magazines = magazines


class SniperRifle(Weapon):
    def __init__(self, team, name, mf, rounds, magazines):
        super().__init__(category="sniper rifle", team=team, name=name, manufacturer=mf)
        self.rounds = rounds
        self.magazines = magazines


class Shotgun(Weapon):
    def __init__(self, team, name, mf, rounds):
        super().__init__(category="shotgun", team=team, name=name, manufacturer=mf)
        self.rounds = rounds
        self.max_rounds = self.rounds * 3


SCARL =        AssaultRifle(team=HECU,  name="SCAR-L CQC",  mf=FN,            rounds=30, magazines=...)
M16A4 =        AssaultRifle(team=HECU,  name="M16A4",       mf=Colt_FN,       rounds=30, magazines=...)
G36C =         AssaultRifle(team=HECU,  name="G36C",        mf=H_K,           rounds=30, magazines=...)
HK416 =        AssaultRifle(team=SWAT,  name="HK416 D10RS", mf=H_K,           rounds=30, magazines=...)
DDM4V7 =       AssaultRifle(team=SWAT,  name="DDM4 V7",     mf=DanielDefense, rounds=32, magazines=...)
MCXVirtus =    AssaultRifle(team=SWAT,  name="MCX Virtus",  mf=SIG,           rounds=30, magazines=...)


M9A3 =         Pistol(team=HECU, name="M9A3",                  mf=Beretta, rounds=17, magazines=...)
DesertEagle =  Pistol(team=HECU, name="Desert Eagle Mark XIX", mf=IWI,     rounds=7,  magazines=...)
FSMk2 =        Pistol(team=HECU, name="Five-SeveN Mk2",        mf=FN,      rounds=20, magazines=...)
P226 =         Pistol(team=SWAT, name="P226",                  mf=SIG,     rounds=20, magazines=...)
Glock17 =      Pistol(team=SWAT, name="Glock 17 Gen5",         mf=Glock,   rounds=17, magazines=...)
USPCompact =   Pistol(team=SWAT, name="USP Compact",           mf=H_K,     rounds=13, magazines=...)


USMC =         Knife(team=HECU, name="USMC Fighting Knife", mf=KA_BAR)
M9Bayonet =    Knife(team=HECU, name="M9 Bayonet",          mf=Ontario)
RAT7 =         Knife(team=HECU, name="RAT-7",               mf=Ontario)
LMF2 =         Knife(team=SWAT, name="LMF II infantry",     mf=Gerber)
SealPupElite = Knife(team=SWAT, name="Seal Pup Elite",      mf=SOG)
Commander =    Knife(team=SWAT, name="Commander",           mf=Emerson)


M61 =          Grenade(team=HECU, name="M61 Fragmentation Grenade", mf=USA)
M18 =          Grenade(team=HECU, name="AN/M18 Smoke Grenade",      mf=USA)
MK2 =          Grenade(team=HECU, name="MK2 Fragmentation Grenade", mf=USA)
M67 =          Grenade(team=SWAT, name="M67 Fragmentation Grenade", mf=USA)
M84 =          Grenade(team=SWAT, name="M84 Stun Grenade",          mf=USA)
M26 =          Grenade(team=SWAT, name="M26 Fragmentation Grenade", mf=USA)


M134 =         Heavy(team=HECU, name="M134 Minigun",    mf=GE,  rounds=3000, magazines=...)
NSV =          Heavy(team=HECU, name="NSV 12.7mm HMG",  mf=NSV, rounds=150,  magazines=...)
M2HB =         Heavy(team=SWAT, name="Browning M2HB",   mf=USA, rounds=100,  magazines=...)
DShK =         Heavy(team=SWAT, name="DShK 12.7mm HMG", mf=DS,  rounds=50,   magazines=...)


M72 =          Launcher(team=HECU, name="M72 LAW",                     mf=Nammo,    rounds=1,  magazines=...)
FGM148 =       Launcher(team=HECU, name="FGM-148 Javelin",             mf=Raytheon, rounds=1,  magazines=...)
M4 =           Launcher(team=HECU, name="Carl Gustaf M4",              mf=SBD,      rounds=1,  magazines=...)
AT4 =          Launcher(team=SWAT, name="AT4",                         mf=SBD,      rounds=84, magazines=...)
M320 =         Launcher(team=SWAT, name="M320 Grenade Launcher",       mf=H_K,      rounds=1,  magazines=...)
Mk19 =         Launcher(team=SWAT, name="Mk19 Mod 3 Grenade Launcher", mf=GD,       rounds=48, magazines=...)


M40A1 =        SniperRifle(team=HECU, name="M40A1",         mf=Remington, rounds=5,  magazines=...)
Hecate2 =      SniperRifle(team=HECU, name="Hecate II",     mf=PGM,       rounds=7,  magazines=...)
Scout =        SniperRifle(team=HECU, name="Scout",         mf=Steyr,     rounds=10, magazines=...)
Remington700 = SniperRifle(team=SWAT, name="Remington 700", mf=Remington, rounds=5,  magazines=...)
AXMC =         SniperRifle(team=SWAT, name="AXMC",          mf=AI,        rounds=10, magazines=...)
MRAD =         SniperRifle(team=SWAT, name="MRAD",          mf=BF,        rounds=10, magazines=...)


SPAS12 =       Shotgun(team=HECU, name="SPAS-12",           mf=Franchi,    rounds=8)
SXP =          Shotgun(team=HECU, name="SXP Defender",      mf=Winchester, rounds=8)
Mossberg590 =  Shotgun(team=HECU, name="590A1",             mf=Mossberg,   rounds=9)
M4Super90 =    Shotgun(team=SWAT, name="M4 Super 90",       mf=Benelli,    rounds=6)
A300Patrol =   Shotgun(team=SWAT, name="A300 Patrol",       mf=Beretta,    rounds=8)
Remington870 = Shotgun(team=SWAT, name="870 Police Magnum", mf=Remington,  rounds=12)
