import sand3d as s3d

END_SPACING = 30.48
END_RADIUS = 11.0
CENTER_RADIUS = 14.0
HOLE_RADIUS = 4.0
PLATE_THICKNESS = 6.35
WEB_OUTER_Y = 14.07
WEB_INNER_X = 10.4
WEB_INNER_Y = 9.37
WEB_END_X = 23.04
WEB_END_Y = 8.1

plate = s3d.at(s3d.extrude("plate", s3d.circle(END_RADIUS * 2), PLATE_THICKNESS), x=-END_SPACING)
center = s3d.extrude("center", s3d.circle(CENTER_RADIUS * 2), PLATE_THICKNESS)
right = s3d.at(s3d.extrude("right", s3d.circle(END_RADIUS * 2), PLATE_THICKNESS), x=END_SPACING)
web_profiles = [
    [(-END_SPACING, END_RADIUS), (0, WEB_OUTER_Y), (-WEB_INNER_X, WEB_INNER_Y), (-WEB_END_X, WEB_END_Y)],
    [(-END_SPACING, -END_RADIUS), (-WEB_END_X, -WEB_END_Y), (-WEB_INNER_X, -WEB_INNER_Y), (0, -WEB_OUTER_Y)],
    [(END_SPACING, END_RADIUS), (WEB_END_X, WEB_END_Y), (WEB_INNER_X, WEB_INNER_Y), (0, WEB_OUTER_Y)],
    [(END_SPACING, -END_RADIUS), (0, -WEB_OUTER_Y), (WEB_INNER_X, -WEB_INNER_Y), (WEB_END_X, -WEB_END_Y)],
]
webs = [s3d.extrude("web", s3d.poly(points), PLATE_THICKNESS) for points in web_profiles]
s3d.join(plate, center, right, webs)
s3d.hole(plate, END_RADIUS * 2, on=(0, 0))
s3d.hole(plate, HOLE_RADIUS * 2, on=(-END_SPACING, 0))
s3d.hole(plate, HOLE_RADIUS * 2, on=(END_SPACING, 0))