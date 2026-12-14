import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 70.0
AXIAL_THICKNESS = 5.0
SLOT_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 4.0
RIB_COUNT = 6
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
RIB_EMBED = 5.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
radial_wall = outer_radius - inner_radius
ring = s3d.tube("Ring", OUTER_DIAMETER, INNER_DIAMETER, AXIAL_THICKNESS)
s3d.fillet(ring, FILLET_RADIUS, edges="top")
slot = s3d.at(s3d.box("Slot", radial_wall + 2, SLOT_WIDTH, AXIAL_THICKNESS + 2), x=inner_radius + radial_wall / 2, z=-1)
s3d.cut(ring, slot)
rib_center = outer_radius - RIB_EMBED + RIB_HEIGHT / 2
ribs = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, AXIAL_THICKNESS), x=rib_center, on=s3d.ring(RIB_COUNT, 0))
s3d.join(ring, ribs)
s3d.chamfer(ring, CHAMFER_DISTANCE, angle=30)
