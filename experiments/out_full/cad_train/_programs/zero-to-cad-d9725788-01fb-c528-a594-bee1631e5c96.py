import sand3d as s3d
HEIGHT = 60
WIDTH = 80
THICKNESS = 8
R_SHOULDER = 10
R_INNER_FILLET = 3
part = s3d.extrude("Part", s3d.poly([
    s3d.arc(center=(R_INNER_FILLET, R_INNER_FILLET), r=R_INNER_FILLET, start=-90, end=-180),
    s3d.arc(center=(WIDTH - R_INNER_FILLET, R_INNER_FILLET), r=R_INNER_FILLET, start=-90, end=0),
    s3d.arc(center=(WIDTH - R_INNER_FILLET, HEIGHT - R_INNER_FILLET), r=R_INNER_FILLET, start=0, end=90),
    s3d.arc(center=(R_SHOULDER, HEIGHT - R_SHOULDER), r=R_SHOULDER, start=90, end=180),
]), THICKNESS)
s3d.at(part, x=-WIDTH/2, y=-HEIGHT/2)