import sand3d as s3d

WIDTH = 49.99
DEPTH = 80
HEIGHT = 85
DISK_T = 5
CUP_D = 40
CUP_INNER_D = 31
CUP_H = DEPTH
CUP_Z = CUP_D / 2
DISK_Z = HEIGHT - WIDTH / 2

cup = s3d.tube("cup", CUP_D, CUP_INNER_D, CUP_H)
cup = s3d.at(cup, rx=90, y=DEPTH, z=CUP_Z)
disk = s3d.cylinder("disk", WIDTH, DISK_T)
disk = s3d.at(disk, rx=90, y=DISK_T, z=DISK_Z)
body = s3d.join(cup, disk)
s3d.hole(body, 3, on=s3d.Frame((0, 0, DISK_Z), normal=(0, 1, 0)))
