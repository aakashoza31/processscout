import sand3d as s3d
import math

BASE_DIA = 60
TOP_DIA = 40
HEIGHT = 70
LIP_THICKNESS = 5
LIP_HEIGHT = 8
WALL_THICKNESS = 3
CENTRAL_HOLE_DIA = 20
NOTCH_WIDTH = 12
NOTCH_HEIGHT = 4
NOTCH_DEPTH = 3
RIB_WIDTH = 20
RIB_HEIGHT = 5
RIB_THICKNESS = 2
GROOVE_WIDTH = 30
GROOVE_DEPTH = 2
GROOVE_OFFSET = 10

base_radius = BASE_DIA / 2
top_radius = TOP_DIA / 2
taper_slope = (base_radius - top_radius) / (HEIGHT - LIP_HEIGHT)
shell_radial_offset = WALL_THICKNESS * math.sqrt(1 + taper_slope ** 2)
inner_lip_radius = base_radius + LIP_THICKNESS - WALL_THICKNESS
inner_taper_start_radius = base_radius - shell_radial_offset
inner_taper_top_radius = top_radius + taper_slope * WALL_THICKNESS - shell_radial_offset
inner_floor_z = WALL_THICKNESS
inner_ceiling_z = HEIGHT - WALL_THICKNESS

body = s3d.cylinder("body", 2 * (base_radius + LIP_THICKNESS), LIP_HEIGHT)
taper = s3d.at(s3d.cone("taper", BASE_DIA, HEIGHT - LIP_HEIGHT, d2=TOP_DIA), z=LIP_HEIGHT)
s3d.join(body, taper)
s3d.cut(body, s3d.at(s3d.cylinder("lower cavity", 2 * inner_lip_radius, LIP_HEIGHT - inner_floor_z), z=inner_floor_z))
s3d.cut(body, s3d.at(s3d.cone("inner cavity", 2 * inner_taper_start_radius, inner_ceiling_z - LIP_HEIGHT, d2=2 * inner_taper_top_radius), z=LIP_HEIGHT))
s3d.hole(body, CENTRAL_HOLE_DIA, on=s3d.Frame((0, 0, HEIGHT - WALL_THICKNESS)))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=top_radius / 2, z=HEIGHT)
s3d.join(body, rib)
notch_y = -(top_radius - WALL_THICKNESS / 2)
notch = s3d.at(s3d.box("notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, NOTCH_DEPTH), y=notch_y, z=HEIGHT + RIB_THICKNESS - NOTCH_DEPTH)
s3d.cut(body, notch)