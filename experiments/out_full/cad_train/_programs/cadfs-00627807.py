import sand3d as s3d

BASE_X = 1060.45
BASE_Y = 609.6
BASE_THICKNESS = 25.4
FEATURE_HEIGHT = 25.4
RADIUS = 50.8

# The raised end extends below the plate; these offsets centre the complete bounds.
X_SHIFT = -0.2419
Y_SHIFT = 70.06
plate = s3d.at(s3d.box("Plate", BASE_X, BASE_Y, BASE_THICKNESS), x=X_SHIFT, y=Y_SHIFT)

def raised(name, points):
    return s3d.extrude(name, s3d.poly(points), FEATURE_HEIGHT, on=plate.face("top"))

# Profile vertices are source XY coordinates relative to the plate's lower-left corner.
left = raised("LeftRaisedQuadrilateral", [
    (-BASE_X/2 + 137.55, -BASE_Y/2 + 230.69),
    (-BASE_X/2 + 189.94, -BASE_Y/2 + 101.18),
    (-BASE_X/2 + 378.31, -BASE_Y/2 + 177.38),
    (-BASE_X/2 + 325.92, -BASE_Y/2 + 306.89),
])
right = raised("RightRaisedQuadrilateral", [
    (-BASE_X/2 + 740.26, -BASE_Y/2 + 276.37),
    (-BASE_X/2 + 683.11, -BASE_Y/2 + 177.38),
    (-BASE_X/2 + 815.09, -BASE_Y/2 + 101.18),
    (-BASE_X/2 + 872.24, -BASE_Y/2 + 200.17),
])
boss = s3d.at(s3d.cylinder("CircularBoss", 2*RADIUS, FEATURE_HEIGHT), x=X_SHIFT-BASE_X/2+530.71, y=Y_SHIFT-BASE_Y/2+151.98, z=BASE_THICKNESS)
central = raised("CentralRaisedRectangle", [
    (-BASE_X/2 + 378.31, -BASE_Y/2 + 266.28),
    (-BASE_X/2 + 530.71, -BASE_Y/2 + 266.28),
    (-BASE_X/2 + 530.71, -BASE_Y/2 + 405.98),
    (-BASE_X/2 + 378.31, -BASE_Y/2 + 405.98),
])
end = raised("EndRaisedProfile", [
    (-BASE_X/2 + 908.53, -BASE_Y/2 - 0.42),
    (-BASE_X/2 + 972.03, -BASE_Y/2 - 140.12),
    (-BASE_X/2 + 1060.93, -BASE_Y/2 - 140.12),
    (-BASE_X/2 + 1060.93, -BASE_Y/2 - 0.42),
])
small = raised("SmallRaisedRectangle", [
    (-BASE_X/2 + 278.19, -BASE_Y/2 + 72.25),
    (-BASE_X/2 + 354.39, -BASE_Y/2 + 72.25),
    (-BASE_X/2 + 354.39, -BASE_Y/2 + 34.15),
    (-BASE_X/2 + 278.19, -BASE_Y/2 + 34.15),
])
s3d.join(plate, left, right, boss, central, end, small)
