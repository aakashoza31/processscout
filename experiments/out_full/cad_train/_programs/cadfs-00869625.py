import sand3d as s3d

WIDTH = 40
LENGTH = 200
HEIGHT = 330
BASE_Z = 25

body = s3d.box("Body", WIDTH, LENGTH, HEIGHT)
s3d.at(body, z=BASE_Z)