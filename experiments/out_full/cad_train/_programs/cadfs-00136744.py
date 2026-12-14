import sand3d as s3d

TOP_RADIUS = 18
HEIGHT = 50
BOTTOM_RADIUS = 12
# Sketch interpolation points and end directions in the radius-height plane, rounded to 0.01 mm.
PROFILE = [(18, 50), (13.87, 32.11), (17.89, 23.77), (12, 0)]
END_TANGENTS = [(-12.22, -33.02), (-40.11, -70.96)]

profile = [(0, HEIGHT), (TOP_RADIUS, HEIGHT), s3d.spline(PROFILE, tangents=tuple(END_TANGENTS)), (BOTTOM_RADIUS, 0), (0, 0)]
s3d.revolve("RevolvedProfile", profile)
