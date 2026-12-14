import sand3d as s3d

WIDTH = 8
LENGTH = 19.97
HEIGHT = 8
END_RADIUS = WIDTH / 2
HOLE_D = 3.2
CROSS_D = 3.0
END_CENTRE = LENGTH / 2 - END_RADIUS

body = s3d.extrude("body", s3d.poly([(-WIDTH / 2, -LENGTH / 2 + END_RADIUS), (WIDTH / 2, -LENGTH / 2 + END_RADIUS), (WIDTH / 2, LENGTH / 2), (-WIDTH / 2, LENGTH / 2)]), HEIGHT)
end = s3d.at(s3d.cylinder("round_end", WIDTH, HEIGHT), y=-LENGTH / 2 + END_RADIUS)
s3d.join(body, end)
s3d.hole(body, HOLE_D, on=(-0, -END_CENTRE))
side_frame = s3d.Frame((0, -LENGTH / 2 + END_RADIUS, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, CROSS_D, on=side_frame, depth=WIDTH)