import sand3d as s3d

OUTER_DIAMETER = 80.0
PART_LENGTH = 70.0
WALL_THICKNESS = 5.0
RECESSED_DIAMETER = 60.0
RECESSED_DEPTH = 30.0
STIFFENER_WIDTH = 12.0
STIFFENER_HEIGHT = 40.0
STIFFENER_THICKNESS = 5.0
STIFFENER_COUNT = 4
CHAMFER_DISTANCE = 2.0
PENETRATION = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_wall_radius = outer_radius - WALL_THICKNESS
inner_floor_z = WALL_THICKNESS
inner_roof_z = PART_LENGTH - WALL_THICKNESS
opening_radius = RECESSED_DIAMETER / 2
cup = s3d.revolve("Cup", [
    (outer_radius, 0),
    (outer_radius, PART_LENGTH - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, PART_LENGTH),
    (opening_radius + CHAMFER_DISTANCE, PART_LENGTH),
    (opening_radius, PART_LENGTH - CHAMFER_DISTANCE),
    (opening_radius, inner_roof_z),
    (inner_wall_radius, inner_roof_z),
    (inner_wall_radius, inner_floor_z),
    (0, inner_floor_z),
    (0, 0),
])
cup = s3d.at(cup, z=STIFFENER_HEIGHT / 2)
stiffener_frames = s3d.ring(STIFFENER_COUNT, outer_radius + WALL_THICKNESS - STIFFENER_THICKNESS / 2 - PENETRATION).turn(rz=90)
stiffeners = s3d.at(
    s3d.box("Stiffener", STIFFENER_WIDTH, STIFFENER_THICKNESS, STIFFENER_HEIGHT),
    on=stiffener_frames,
)
s3d.join(cup, stiffeners)