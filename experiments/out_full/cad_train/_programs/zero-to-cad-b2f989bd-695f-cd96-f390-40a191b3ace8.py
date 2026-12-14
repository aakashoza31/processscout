import sand3d as s3d

WIDTH = 60
DEPTH = 44.99
HEIGHT = 50
HEAD_D = 44.99
HEAD_H = 20.1
ARM_L = 60
ARM_W = 8
ARM_H = 30
CORNER_R = 2
OVERLAP = 0.1

head = s3d.cylinder("head", HEAD_D, HEAD_H)
head = s3d.at(head, z=HEIGHT-HEAD_H)
arm = s3d.extrude("arm", s3d.rect(ARM_L, ARM_W, r=CORNER_R), ARM_H)
arm = s3d.at(arm, y=18.495)
part = s3d.join(head, arm)