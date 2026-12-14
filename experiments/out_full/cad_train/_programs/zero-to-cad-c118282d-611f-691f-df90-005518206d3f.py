import sand3d as s3d

BASE_SIDE = 10.0
HOUSING_HEIGHT = 20.0
TOP_RADIUS = 4.0

bottom = s3d.superellipse(BASE_SIDE, BASE_SIDE, n=4)
section1 = s3d.at(s3d.superellipse(7.0, 7.0, n=3.6), z=HOUSING_HEIGHT * 0.4)
section2 = s3d.at(s3d.superellipse(5.6, 5.6, n=3.2), z=HOUSING_HEIGHT * 0.55)
section3 = s3d.at(s3d.superellipse(4.0, 4.0, n=2.6), z=HOUSING_HEIGHT * 0.7)
section4 = s3d.at(s3d.superellipse(5.6, 5.6, n=2.3), z=HOUSING_HEIGHT * 0.85)
top = s3d.at(s3d.circle(TOP_RADIUS * 2), z=HOUSING_HEIGHT)
housing = s3d.loft("Loft", bottom, section1, section2, section3, section4, top)