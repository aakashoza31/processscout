import sand3d as s3d
import math

INNER_RADIUS = 11.5
OUTER_RADIUS = 12.5
EXTRUDE_DEPTH = 15.0
OFFSET_DISTANCE = 25.0

# Sketch endpoint coordinates (mm), rounded to 0.01; these define the two boundary-line directions.
E2_INNER = math.degrees(math.atan2(5.80, -9.93))
E2_OUTER = math.degrees(math.atan2(6.34, -10.77))
E3_INNER = math.degrees(math.atan2(4.95, -10.38))
E3_OUTER = math.degrees(math.atan2(5.57, -11.19))

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=E3_OUTER, end=E2_OUTER + 360),
    (INNER_RADIUS * math.cos(math.radians(E2_INNER)), INNER_RADIUS * math.sin(math.radians(E2_INNER))),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=E2_INNER + 360, end=E3_INNER),
])
part = s3d.extrude("AnnularExtrusion", profile, EXTRUDE_DEPTH)