import sand3d as s3d
import math

CHANNEL_LENGTH = 80.0
OUTER_FLAT_TO_FLAT = 40.0
WALL_THICKNESS = 1.0
FLANGE_THICKNESS = 4.0
FLANGE_EXTENSION = 15.0
HOLE_DIAMETER = 3.5
HOLE_SPACING = 12.0
HOLE_COUNT = 5
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_FLAT_TO_FLAT / 2
flange_diameter = OUTER_FLAT_TO_FLAT + 2 * FLANGE_EXTENSION
flange_radius = flange_diameter / 2
inner_radius = outer_radius - WALL_THICKNESS / math.cos(math.pi / 6)
inner_flange_radius = flange_radius - WALL_THICKNESS / math.cos(math.pi / 6)
cavity_bottom = WALL_THICKNESS

channel = s3d.at(s3d.extrude("channel", s3d.polygon(6, outer_radius * 2), CHANNEL_LENGTH), z=FLANGE_THICKNESS, rz=30)
flange = s3d.at(s3d.extrude("flange", s3d.polygon(6, flange_radius * 2), FLANGE_THICKNESS), rz=30)
s3d.join(channel, flange)
flange_cavity = s3d.at(s3d.extrude("flange cavity", s3d.polygon(6, inner_flange_radius * 2), FLANGE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS, rz=30)
s3d.cut(channel, flange_cavity)
channel_cavity = s3d.at(s3d.extrude("channel cavity", s3d.polygon(6, inner_radius * 2), CHANNEL_LENGTH + WALL_THICKNESS - (-FLANGE_THICKNESS + WALL_THICKNESS)), z=WALL_THICKNESS, rz=30)
s3d.cut(channel, channel_cavity)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.chamfer(channel, CHAMFER_DISTANCE, angle=45)
