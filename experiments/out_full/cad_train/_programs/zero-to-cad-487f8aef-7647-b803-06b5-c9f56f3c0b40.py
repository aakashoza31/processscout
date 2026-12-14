import sand3d as s3d
import math

RADIUS = 30.0
HEIGHT = 20.0
THICKNESS = 5.0
TAPER_HEIGHT = 6.0
TAPER_WIDTH = 8.0
TOP_FILLET = 2.0
CHAMFER = 1.0
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 8.0
HOLE_POSITION_1 = 12.0
HOLE_POSITION_2 = 22.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 3.0

corner = (RADIUS - TAPER_WIDTH, HEIGHT)
prev = (RADIUS, HEIGHT - TAPER_HEIGHT)
nxt = (0.0, HEIGHT)
u0 = (prev[0] - corner[0], prev[1] - corner[1])
v0 = (nxt[0] - corner[0], nxt[1] - corner[1])
u_len = math.hypot(*u0)
v_len = math.hypot(*v0)
u = (u0[0] / u_len, u0[1] / u_len)
v = (v0[0] / v_len, v0[1] / v_len)
theta = math.acos(u[0] * v[0] + u[1] * v[1])
td = TOP_FILLET / math.tan(theta / 2)
tangent_a = (corner[0] + u[0] * td, corner[1] + u[1] * td)
tangent_b = (corner[0] + v[0] * td, corner[1] + v[1] * td)
bis = (u[0] + v[0], u[1] + v[1])
bl = math.hypot(*bis)
cd = TOP_FILLET / math.sin(theta / 2)
center = (corner[0] + bis[0] / bl * cd, corner[1] + bis[1] / bl * cd)
a0 = math.atan2(tangent_a[1] - center[1], tangent_a[0] - center[0])
a1 = math.atan2(tangent_b[1] - center[1], tangent_b[0] - center[0])
arc = s3d.arc(center=center, r=TOP_FILLET, start=math.degrees(a0), end=math.degrees(a1))
taper_length = math.hypot(TAPER_WIDTH, TAPER_HEIGHT)
taper_point = (RADIUS + TAPER_WIDTH / taper_length * CHAMFER, HEIGHT - TAPER_HEIGHT - TAPER_HEIGHT / taper_length * CHAMFER)
profile = s3d.poly([(0, 0), (RADIUS, 0), (RADIUS, HEIGHT - TAPER_HEIGHT - CHAMFER), (RADIUS - CHAMFER, HEIGHT - TAPER_HEIGHT), taper_point, tangent_a, arc, (0, HEIGHT)])
base = s3d.revolve("Base", profile)
boss_x = (RADIUS - TAPER_WIDTH / 2) / 2
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=boss_x, z=HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=[(HOLE_POSITION_1, 0, HEIGHT + BOSS_HEIGHT), (HOLE_POSITION_2, 0, HEIGHT + BOSS_HEIGHT)])
s3d.hole(base, HOLE_DIAMETER, on=[(HOLE_POSITION_1, 0, HEIGHT + BOSS_HEIGHT), (HOLE_POSITION_2, 0, HEIGHT + BOSS_HEIGHT)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))