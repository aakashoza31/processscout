import sand3d as s3d

WIDTH = 26
HEIGHT = 90
FOOT_H = 9
FOOT_D = 26
SHAFT_D = 7
SHAFT_H = 75
TIP_D = 3.5
TIP_H = 6

foot = s3d.revolve("flared foot", [(0, 0), (FOOT_D / 2, 0), (10, 2), (7, 5), (SHAFT_D / 2, FOOT_H), (0, FOOT_H)])
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_D, SHAFT_H), z=FOOT_H)
tip = s3d.at(s3d.cylinder("tip", TIP_D, TIP_H), z=FOOT_H + SHAFT_H)
s3d.join(foot, shaft, tip)