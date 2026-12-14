import sand3d as s3d

L = 80.0
H = 30.0
F = 20.0
t_w = 5.0
t_f = 8.0
wall_thickness = 1.0
chamfer_dist = 1.0

outer_profile = s3d.poly([
    (-F + chamfer_dist, -H / 2),
    (F - chamfer_dist, -H / 2),
    (F, -H / 2 + chamfer_dist),
    (F, -H / 2 + t_f - chamfer_dist),
    (F - chamfer_dist, -H / 2 + t_f),
    (t_w / 2, -H / 2 + t_f),
    (t_w / 2, H / 2 - t_f),
    (F - chamfer_dist, H / 2 - t_f),
    (F, H / 2 - t_f + chamfer_dist),
    (F, H / 2 - chamfer_dist),
    (F - chamfer_dist, H / 2),
    (-F + chamfer_dist, H / 2),
    (-F, H / 2 - chamfer_dist),
    (-F, H / 2 - t_f + chamfer_dist),
    (-F + chamfer_dist, H / 2 - t_f),
    (-t_w / 2, H / 2 - t_f),
    (-t_w / 2, -H / 2 + t_f),
    (-F + chamfer_dist, -H / 2 + t_f),
    (-F, -H / 2 + t_f - chamfer_dist),
    (-F, -H / 2 + chamfer_dist),
])
inner_profile = s3d.offset(s3d.poly([
    (-F, -H / 2),
    (F, -H / 2),
    (F, -H / 2 + t_f),
    (t_w / 2, -H / 2 + t_f),
    (t_w / 2, H / 2 - t_f),
    (F, H / 2 - t_f),
    (F, H / 2),
    (-F, H / 2),
    (-F, H / 2 - t_f),
    (-t_w / 2, H / 2 - t_f),
    (-t_w / 2, -H / 2 + t_f),
    (-F, -H / 2 + t_f),
]), -wall_thickness)
outer = s3d.extrude("channel", outer_profile, L)
cutter = s3d.extrude("cavity tool", inner_profile, L + 2 * wall_thickness)
cutter = s3d.at(cutter, z=-wall_thickness)
s3d.cut(outer, cutter)