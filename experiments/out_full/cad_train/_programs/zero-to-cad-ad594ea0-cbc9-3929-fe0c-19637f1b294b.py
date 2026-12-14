import sand3d as s3d

HEX_RADIUS = 30.0
NUT_THICKNESS = 15.0
CLEARANCE_DIAMETER = 12.0
CHAMFER_DISTANCE = 1.0

# Six radius-30 hex corners; the third-to-fourth side is replaced by its specified bowed arc.
HEX_CORNERS = [
    (25.98, -15.0),
    (25.98, 15.0),
    (0.0, 30.0),
    (-25.98, 15.0),
    (-25.98, -15.0),
    (0.0, -30.0),
]
profile = s3d.poly([
    HEX_CORNERS[0],
    HEX_CORNERS[1],
    HEX_CORNERS[2],
    s3d.arc(center=(-32.99, 57.14), r=42.716, start=-39.46, end=-80.58),
    HEX_CORNERS[3],
    HEX_CORNERS[4],
    HEX_CORNERS[5],
])
nut = s3d.extrude("Nut", profile, NUT_THICKNESS)
s3d.hole(nut, CLEARANCE_DIAMETER)
s3d.chamfer(nut, CHAMFER_DISTANCE, edges="side", angle=25)
