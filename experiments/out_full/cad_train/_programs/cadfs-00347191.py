import sand3d as s3d

SHAFT_X = 9.525
SHAFT_Z = 9.456
SHAFT_L = 50.8
PIN_D = 4.5
PIN_L = 3.18

shaft = s3d.at(s3d.extrude("shaft", s3d.ellipse(SHAFT_X, SHAFT_Z), SHAFT_L), rx=-90)
pin = s3d.at(s3d.cylinder("end pin", PIN_D, PIN_L), rx=-90, y=SHAFT_L)
part = s3d.join(shaft, pin)
