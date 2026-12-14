import sand3d as s3d

BASE_WIDTH = 136
BASE_HEIGHT = 116
BASE_THICKNESS = 2
BOSS_HEIGHT = 10

solid = s3d.box("solid", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
bosses = [
    s3d.at(s3d.box("boss", 11, 31, BOSS_HEIGHT), x=47.5, y=17.5, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 16, 10, BOSS_HEIGHT), x=21, y=42, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 16, 10, BOSS_HEIGHT), x=-34, y=42, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 5, 86, BOSS_HEIGHT), x=-62.5, y=-1, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=-49, y=42, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=-19, y=42, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=6, y=42, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=36, y=42, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=61, y=30, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=61, y=19.5, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=61, y=9, z=BASE_THICKNESS),
    s3d.at(s3d.box("boss", 10, 8, BOSS_HEIGHT), x=61, y=-1.5, z=BASE_THICKNESS),
]
s3d.join(solid, bosses)
cuts = [
    s3d.at(s3d.box("cut", 5, 86, 9.3), x=-62.5, y=-1, z=9.35),
    s3d.at(s3d.box("cut", 16, 10, 10.5), x=21, y=42, z=8.75),
    s3d.at(s3d.box("cut", 16, 10, 10.5), x=-34, y=42, z=8.75),
]
s3d.cut(solid, cuts)
