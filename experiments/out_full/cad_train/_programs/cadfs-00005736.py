import sand3d as s3d
import math
BASE_WIDTH = 10.0
BASE_LENGTH = 88.0
BASE_THICKNESS = 2.0
RAIL_WIDTH = 1.0
RAIL_INNER_X = 4.0
RAIL_HEIGHT = 2.0
END_SPAN = 16.82
END_LENGTH = BASE_LENGTH / 2 - END_SPAN
END_HEIGHT = 4.0
HOLE_RADIUS = 1.45
HOLE_OFFSET = 20.0
HOLE_DEPTH = 25.0

part = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
rails = s3d.at(s3d.box("LongitudinalRail", RAIL_WIDTH, BASE_LENGTH, RAIL_HEIGHT), x=RAIL_INNER_X + RAIL_WIDTH / 2, z=BASE_THICKNESS)
rail_other = s3d.transform(s3d.copy(rails), mirror="x")
s3d.join(part, rails, rail_other)
end_profile = s3d.rect(RAIL_INNER_X * 2, END_LENGTH)
end = s3d.at(s3d.extrude("RaisedEnd", end_profile, END_HEIGHT), y=(END_SPAN + BASE_LENGTH / 2) / 2, z=BASE_THICKNESS)
end_other = s3d.transform(s3d.copy(end), mirror="y")
s3d.join(part, end, end_other)
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.grid(1, 2, 0, HOLE_OFFSET * 2))