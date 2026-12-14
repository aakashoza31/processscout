import sand3d as s3d

OUTER_RADIUS = 50.0
PLATE_THICKNESS = 8.0
RIM_RADIUS = 46.0
RECESS_DEPTH = 2.0
OUTER_FILLET = 2.0
MARK_DEPTH = 2.0
SMALL_MARK_RADIUS = 1.5

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.fillet(plate, OUTER_FILLET, edges="top bottom")
recess_tool = s3d.at(s3d.cylinder("Recess tool", RIM_RADIUS * 2, RECESS_DEPTH + 0.3), z=PLATE_THICKNESS - RECESS_DEPTH / 2.0 + 0.05 - (RECESS_DEPTH + 0.3) / 2.0)
s3d.cut(plate, recess_tool)
mark_bottom = PLATE_THICKNESS - RECESS_DEPTH - 0.2
central = s3d.at(s3d.box("Central emblem cutter", 30.0, 24.0, MARK_DEPTH + 0.4), y=-3.0, z=mark_bottom)
s3d.fillet(central, 0.7, edges="all")
s3d.cut(plate, central)
crown = s3d.at(s3d.cylinder("Crown cutter", 30.0, MARK_DEPTH + 0.4), z=mark_bottom)
s3d.cut(plate, crown)
divider = s3d.at(s3d.box("Divider cutter", 1.0, 24.0, MARK_DEPTH + 0.4), y=-3.0, z=mark_bottom)
s3d.fillet(divider, 0.2, edges="all")
s3d.cut(plate, divider)
details = s3d.at(s3d.cylinder("Circular detail cutters", SMALL_MARK_RADIUS * 2, MARK_DEPTH + 0.4), x=0, y=16.03, z=mark_bottom)
s3d.cut(plate, s3d.at(s3d.copy(details), x=-7.5))
s3d.cut(plate, s3d.at(details, x=7.5))
bar = s3d.box("Radial mark cutter", 11.0, 2.4, MARK_DEPTH + 0.4)
marks = [(-21.0, -2.0, 0.0), (21.0, -2.0, 0.0), (-25.0, -2.0, 0.0), (25.0, -2.0, 0.0), (-8.0, 23.0, 35.0), (8.0, 23.0, -35.0), (-13.0, 27.0, 55.0), (13.0, 27.0, -55.0), (-8.0, -22.0, 0.0), (8.0, -22.0, 0.0)]
for x, y, angle in marks:
    cutter = s3d.at(s3d.copy(bar), x=x, y=y, z=mark_bottom, rz=angle)
    s3d.fillet(cutter, 0.65, edges="all")
    s3d.cut(plate, cutter)
s3d.delete(bar)
slot = s3d.box("Engraved slot cutter", 7.0, 2.2, MARK_DEPTH + 0.4)
slots = [(-11.0, -22.0), (11.0, -22.0), (-19.0, 12.0), (19.0, 12.0)]
for x, y in slots:
    cutter = s3d.at(s3d.copy(slot), x=x, y=y, z=mark_bottom)
    s3d.fillet(cutter, 0.8, edges="all")
    s3d.cut(plate, cutter)
s3d.delete(slot)