import sand3d as s3d
PLATE_WIDTH = 60.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 2.0
RELIEF_HEIGHT = 2.0
DOME_RADIUS = 2.0
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Rounded coordinate landmarks trace the three emblem bands and three fitted sketch regions.
band_outer = s3d.extrude("Outer curved band", s3d.poly([(4.53,-21.40),(18.52,-11.48),(21.48,-13.41),(21.96,5.33),(18.0,-8.0),(4.53,-21.40)]), RELIEF_HEIGHT, on=plate.face("top"))
band_middle = s3d.extrude("Middle curved band", s3d.poly([(8.69,-15.82),(15.99,-0.24),(19.62,-0.43),(10.37,16.02),(12.0,-1.0),(8.69,-15.82)]), RELIEF_HEIGHT, on=plate.face("top"))
band_inner = s3d.extrude("Inner curved band", s3d.poly([(9.73,-10.34),(7.91,6.00),(10.79,7.49),(-4.35,16.97),(4.0,5.0),(9.73,-10.34)]), RELIEF_HEIGHT, on=plate.face("top"))
relief_a = s3d.extrude("Spline relief 1", s3d.poly([(4.60,-7.43),(6.57,-5.94),(7.74,-1.57),(7.05,.38),(4.95,1.48),(2.46,1.95),(.35,-1.22),(2.23,-2.05),(5.31,-2.48),(4.16,-4.86),(3.03,-5.71)]), RELIEF_HEIGHT, on=plate.face("top"))
relief_b = s3d.extrude("Spline relief 2", s3d.poly([(2.61,-3.89),(-4.83,-3.70),(-7.51,-4.46),(-5.57,-6.29),(-6.07,-9.79),(-4.89,-15.13),(-3.27,-13.34),(-4.45,-8.59),(-3.56,-6.45),(1.14,-5.96),(1.53,-8.82)]), RELIEF_HEIGHT, on=plate.face("top"))
relief_c = s3d.extrude("Spline relief 3", s3d.poly([(-9.82,-9.77),(-10.24,-10.73),(-8.83,-11.56),(-7.38,-8.44),(-7.78,-6.25),(-7.95,-2.94),(-5.99,-.84),(-12.85,1.14),(-17.66,-.54),(-16.18,-1.74),(-9.47,-1.41)]), RELIEF_HEIGHT, on=plate.face("top"))
detail1 = s3d.at(s3d.sphere("Rounded detail 1", 2*DOME_RADIUS), x=-9.49, y=18.17, z=0.7)
detail2 = s3d.at(s3d.sphere("Rounded detail 2", 2*DOME_RADIUS), x=6.58, y=18.02, z=0.7)
detail3 = s3d.at(s3d.sphere("Rounded detail 3", 2*DOME_RADIUS), x=20.96, y=9.97, z=0.7)
s3d.join(plate, band_outer, band_middle, band_inner, relief_a, relief_b, relief_c, detail1, detail2, detail3)