import sand3d as s3d

OUTER_DIAMETER = 80
CYL_LENGTH = 70
RIM_WIDTH = 20
RIM_HEIGHT = 15
WALL_THICKNESS = 5
BORE_DIAMETER = 30
HOLE_DIAMETER = 6
HOLE_OFFSET_RADIUS = 30
CHAMFER_DISTANCE = 2

part = s3d.cylinder("Part", OUTER_DIAMETER, CYL_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", OUTER_DIAMETER + 2 * RIM_WIDTH, RIM_HEIGHT), z=CYL_LENGTH)
s3d.join(part, flange)
s3d.hole(part, BORE_DIAMETER)

lower_cavity_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
upper_cavity_radius = OUTER_DIAMETER / 2 + RIM_WIDTH - WALL_THICKNESS
lower_cavity_height = CYL_LENGTH - 2 * WALL_THICKNESS
upper_cavity_height = RIM_HEIGHT - WALL_THICKNESS
lower_cavity = s3d.at(s3d.cylinder("Lower cavity", 2 * lower_cavity_radius, lower_cavity_height), z=WALL_THICKNESS)
upper_cavity = s3d.at(s3d.cylinder("Upper cavity", 2 * upper_cavity_radius, upper_cavity_height), z=CYL_LENGTH)
s3d.join(lower_cavity, upper_cavity)
s3d.cut(part, lower_cavity)

holes = s3d.at(s3d.cylinder("Hole cutter", HOLE_DIAMETER, WALL_THICKNESS * 5), z=CYL_LENGTH + RIM_HEIGHT - WALL_THICKNESS * 2.5)
s3d.cut(part, s3d.at(holes, on=s3d.ring(4, HOLE_OFFSET_RADIUS, angle=90)))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")