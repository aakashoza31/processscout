import sand3d as s3d
W = 80
H = 50
TH = 5
ARC_OFFSET = 10
profile = s3d.poly([(-W / 2, -H / 2), (W / 2, -H / 2), (W / 2, H / 2 - ARC_OFFSET), s3d.arc(center=(W / 2 - ARC_OFFSET / 2, H / 2 - ARC_OFFSET / 2), r=ARC_OFFSET / 2 ** 0.5, start=-45, end=135), (-W / 2 + ARC_OFFSET, H / 2), s3d.arc(center=(-W / 2 + ARC_OFFSET / 2, H / 2 - ARC_OFFSET / 2), r=ARC_OFFSET / 2 ** 0.5, start=45, end=225)])
profile_solid = s3d.extrude("Profile", profile, TH)