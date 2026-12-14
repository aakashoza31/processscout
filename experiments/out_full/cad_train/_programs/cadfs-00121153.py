import sand3d as s3d

WIDTH = 12.5
LENGTH = 23.2
HEIGHT = 22.0
BOSS_HEIGHT = 5.0
PIN_HEIGHT = 1.75
PIN_DIAMETER = 3.4

body = s3d.box("body", WIDTH, LENGTH, HEIGHT)
boss = s3d.at(s3d.cylinder("boss", WIDTH, BOSS_HEIGHT), y=(LENGTH - WIDTH) / 2, z=HEIGHT)
pin = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, PIN_HEIGHT), y=(LENGTH - WIDTH) / 2, z=HEIGHT + BOSS_HEIGHT)
s3d.join(body, boss, pin)