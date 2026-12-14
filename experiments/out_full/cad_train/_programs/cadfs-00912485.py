import sand3d as s3d
import math

OUTER_RADIUS = 22.5
WALL_RADIUS = 19.5
WALL_CHORD_OFFSET = 3.5
INNER_RAIL_OFFSET = 5.5
INNER_RAIL_RADIUS = 17.5
PLATE_THICKNESS = 5.0
WALL_HEIGHT = 25.0
BASE_Z = 25.0

wall_half_chord = math.sqrt(WALL_RADIUS**2 - WALL_CHORD_OFFSET**2)
rail_half_chord = math.sqrt(INNER_RAIL_RADIUS**2 - INNER_RAIL_OFFSET**2)
wall_angle = math.degrees(math.asin(WALL_CHORD_OFFSET / WALL_RADIUS))

rim = s3d.extrude("BaseRim", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
s3d.hole(rim, WALL_RADIUS * 2)
wall = s3d.extrude("RaisedSemicircle", s3d.poly([
    (-wall_half_chord, -WALL_CHORD_OFFSET),
    s3d.arc(center=(0, 0), r=WALL_RADIUS, start=180 + wall_angle, end=360 - wall_angle),
    (wall_half_chord, -WALL_CHORD_OFFSET),
]), WALL_HEIGHT)
strip = s3d.extrude("NarrowStrip", s3d.rect(38.0, 1.0), PLATE_THICKNESS)
lower_strip = s3d.extrude("LowerStrip", s3d.poly([
    (-rail_half_chord, -INNER_RAIL_OFFSET),
    (rail_half_chord, -INNER_RAIL_OFFSET),
    (wall_half_chord, -WALL_CHORD_OFFSET),
    (-wall_half_chord, -WALL_CHORD_OFFSET),
]), PLATE_THICKNESS)
s3d.join(rim, wall, strip, lower_strip)
