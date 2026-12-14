import sand3d as s3d


def linear_bearing_assembly():
    bearing_mount = bearing_mount_body()
    sliding_rod = smooth_rod(bearing_mount, "sliding_rod", x=0.01, y=-21.15, z=0.4, rx=-5.96)
    return s3d.assembly("linear_bearing_assembly", bearing_mount, sliding_rod)


def smooth_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-40.8, 40.8))
    return sliding_rod


def bearing_mount_body():
    linear_bearing_piece = linear_bearing("bearing_mount_piece")
    linear_bearing_piece = s3d.transform(linear_bearing_piece, x=0.01, y=9.54, z=294.24, rx=-5.96)
    return s3d.group("bearing_mount", linear_bearing_piece)


def sliding_rod_body(name):
    linear_smooth_rod_piece = linear_smooth_rod(f"{name}_piece")
    linear_smooth_rod_piece = s3d.transform(linear_smooth_rod_piece, x=0, y=0, z=204, rx=0, ry=0, rz=0)
    return s3d.group(name, linear_smooth_rod_piece)


def linear_bearing(name, w=25, d=25, length=45, bore_d=8, shaft_d=15, shaft_length=40):
    flange_t = 5
    flange = s3d.extrude(name, s3d.rect(w, d, r=4), flange_t)
    flange = s3d.at(flange, z=-22.5)
    tube = s3d.extrude("tube", s3d.circle(shaft_d), shaft_length)
    tube = s3d.at(tube, z=-17.5)
    s3d.join(flange, tube)
    s3d.hole(flange, bore_d)
    return flange


def linear_smooth_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 408.0, both=True))
