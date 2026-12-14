import sand3d as s3d

L = 80.0
H = 60.0
B = 30.0
t_flange = 5.0
t_web = 4.0
chamfer_dim = 1.0
hole_dia = 3.0
edge_margin = 5.0

profile = s3d.poly([
    (0, -H / 2), (t_web / 2, -H / 2),
    (t_web / 2, -t_flange / 2), (B / 2, -t_flange / 2),
    (B / 2, t_flange / 2), (t_web / 2, t_flange / 2),
    (t_web / 2, H / 2), (0, H / 2),
    (-t_web / 2, H / 2), (-t_web / 2, t_flange / 2),
    (-B / 2, t_flange / 2), (-B / 2, -t_flange / 2),
    (-t_web / 2, -t_flange / 2), (-t_web / 2, -H / 2)
], chamfer=chamfer_dim)
beam = s3d.extrude("I_beam", profile, L)
s3d.hole(beam, hole_dia, on=(0, 0), depth=L)