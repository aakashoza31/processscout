import sand3d as s3d

PLATE_SIZE = 100.0
PLATE_THICKNESS = 10.0
OUTER_CORNER_RADIUS = 5.0
CENTRAL_POCKET_DIAMETER = 40.0
RADIAL_HOLE_DIAMETER = 8.0
RADIAL_HOLE_COUNT = 12
RADIAL_HOLE_RADIUS = 35.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 4.0
CHAMFER_DISTANCE = 0.5
CORNER_HOLE_DIAMETER = 5.0
CORNER_HOLE_OFFSET = 12.0

half = PLATE_SIZE / 2
rib_offset = RADIAL_HOLE_RADIUS + RADIAL_HOLE_DIAMETER / 2 + 4
rib_span = PLATE_SIZE - 2 * OUTER_CORNER_RADIUS
plate = s3d.extrude("Plate", s3d.poly([(-half + CHAMFER_DISTANCE, -half), (half - CHAMFER_DISTANCE, -half), (half, -half + CHAMFER_DISTANCE), (half, half - CHAMFER_DISTANCE), (half - CHAMFER_DISTANCE, half), (-half + CHAMFER_DISTANCE, half), (-half, half - CHAMFER_DISTANCE), (-half, -half + CHAMFER_DISTANCE)]), PLATE_THICKNESS)
plate = s3d.at(plate, z=5)
tabs = s3d.at(s3d.box("Tabs", TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS), x=-half-TAB_LENGTH/2)
tabs = s3d.join(tabs, s3d.at(s3d.box("Tab_Right", TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS), x=half+TAB_LENGTH/2), s3d.at(s3d.box("Tab_Bottom", TAB_WIDTH, TAB_LENGTH, PLATE_THICKNESS), y=-half-TAB_LENGTH/2), s3d.at(s3d.box("Tab_Top", TAB_WIDTH, TAB_LENGTH, PLATE_THICKNESS), y=half+TAB_LENGTH/2))
plate = s3d.join(plate, tabs)
ribs = s3d.at(s3d.box("Rib_One", RIB_THICKNESS, rib_span, RIB_HEIGHT), y=rib_offset, z=PLATE_THICKNESS+5)
ribs = s3d.join(ribs, s3d.at(s3d.box("Rib_Two", rib_span, RIB_THICKNESS, RIB_HEIGHT), x=rib_offset, z=PLATE_THICKNESS+5))
plate = s3d.join(plate, ribs)
s3d.hole(plate, CENTRAL_POCKET_DIAMETER)
s3d.hole(plate, RADIAL_HOLE_DIAMETER, on=s3d.ring(RADIAL_HOLE_COUNT, RADIAL_HOLE_RADIUS))
corner = PLATE_SIZE/2 - CORNER_HOLE_OFFSET
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=[(corner, corner), (-corner, corner), (-corner, -corner), (corner, -corner)])