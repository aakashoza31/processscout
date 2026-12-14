import sand3d as s3d

L = 80.0
W = 40.0
H = 30.0
wall = 10.0
slot_w = 20.0
slot_h = 10.0
slot_offset = 5.0
cham = 2.0
pocket_depth = 5.0

housing = s3d.extrude("Housing", s3d.poly([(-L / 2, -W / 2), (L / 2 - cham, -W / 2), (L / 2, -W / 2 + cham), (L / 2, W / 2 - cham), (L / 2 - cham, W / 2), (-L / 2, W / 2)]), H)
s3d.cut(housing, s3d.at(s3d.box("Inner cavity", L - 2 * wall, W - 2 * wall, H - 2 * wall), z=wall))
cutter_depth = wall + 2.0
slot = s3d.at(s3d.box("Side slot", cutter_depth, slot_w, slot_h), x=-L / 2 + cutter_depth / 2, z=slot_offset)
s3d.cut(housing, slot)
pocket_cutter_depth = pocket_depth + 1.0
pocket = s3d.at(s3d.box("Top pocket", L - 2 * wall, W - 2 * wall, pocket_cutter_depth), z=H - pocket_depth)
s3d.cut(housing, pocket)