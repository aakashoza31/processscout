import sand3d as s3d

overall_length = 80.0
overall_height = 40.0
overall_thickness = 10.0
tab_length = 20.0
tab_height = 20.0
wall_thickness = 2.0
rib_width = 4.0
rib_thickness = 2.0
rib_spacing = 8.0
slot_width = 8.0
slot_height = 20.0
hole_radius = 5.0

inner_x = overall_length - 2 * wall_thickness
inner_y = overall_height - 2 * wall_thickness
plate = s3d.box("Result", overall_length, overall_height, overall_thickness)
tab = s3d.at(s3d.box("End tab", tab_length, tab_height, overall_thickness), x=overall_length / 2 - tab_length / 2, y=overall_height / 2 + tab_height / 2)
s3d.join(plate, tab)
s3d.pocket(plate, s3d.rect(slot_width, slot_height), depth=overall_thickness)
s3d.hole(plate, hole_radius * 2, on=(overall_length / 2 - tab_length / 2, overall_height / 2 + tab_height / 2))
ribs = s3d.at(s3d.box("Rib", rib_width, inner_x, rib_thickness), on=s3d.grid(4, 1, rib_spacing).move(y=-53), z=wall_thickness)
s3d.join(plate, ribs)
interior = s3d.at(s3d.box("Interior cutter", inner_x, inner_y, overall_thickness - 2 * wall_thickness), z=wall_thickness)
s3d.cut(plate, interior)