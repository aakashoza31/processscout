import sand3d as s3d

OVERALL_DIA = 80
CAP_HEIGHT = 30
WALL_THK = 4
BOSS_DIA = 30
BOSS_HEIGHT = 20
BOSS_FILLET = 1
HOLE_DIA = 5
HOLE_OFFSET = OVERALL_DIA / 2 - 10
RIB_THK = 2
RIB_HEIGHT = 8

outer_radius = OVERALL_DIA / 2
inner_radius = outer_radius - WALL_THK

cap = s3d.cylinder("cap", OVERALL_DIA, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity_tool", OVERALL_DIA - 2 * WALL_THK, CAP_HEIGHT - WALL_THK), z=WALL_THK)
s3d.cut(cap, cavity)

boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=WALL_THK - 0.5)
s3d.fillet(boss, BOSS_FILLET)
s3d.join(cap, boss)

rib = s3d.at(s3d.box("rib", RIB_THK, RIB_HEIGHT, CAP_HEIGHT), x=outer_radius - RIB_THK / 2)
s3d.join(cap, rib)

s3d.hole(cap, HOLE_DIA, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])