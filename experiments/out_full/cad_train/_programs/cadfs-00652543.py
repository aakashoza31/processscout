import sand3d as s3d

OUTER_LEFT = -86.94
OUTER_RIGHT = 96.43
OUTER_BOTTOM = -124.02
OUTER_TOP = 111.9
INNER_LEFT = -75.24
INNER_RIGHT = 87.71
INNER_BOTTOM = -111.14
INNER_TOP = 99.88
OFFSET_DISTANCE = 25.4
EXTRUSION_DEPTH = 3.556

outer_width = OUTER_RIGHT - OUTER_LEFT
outer_height = OUTER_TOP - OUTER_BOTTOM
inner_width = INNER_RIGHT - INNER_LEFT
inner_height = INNER_TOP - INNER_BOTTOM
side_width = (outer_width - inner_width) / 2
end_height = (outer_height - inner_height) / 2
frame = s3d.extrude("frame", s3d.rect(side_width, outer_height), EXTRUSION_DEPTH)
left = s3d.at(s3d.extrude("left", s3d.rect(side_width, outer_height), EXTRUSION_DEPTH), x=-outer_width / 2 + side_width / 2)
right = s3d.at(s3d.extrude("right", s3d.rect(side_width, outer_height), EXTRUSION_DEPTH), x=outer_width / 2 - side_width / 2)
top = s3d.at(s3d.extrude("top", s3d.rect(outer_width, end_height), EXTRUSION_DEPTH), y=outer_height / 2 - end_height / 2)
bottom = s3d.at(s3d.extrude("bottom", s3d.rect(outer_width, end_height), EXTRUSION_DEPTH), y=-outer_height / 2 + end_height / 2)
s3d.delete(frame)
frame = s3d.join(left, right, top, bottom)