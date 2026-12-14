import sand3d as s3d


def sliding_collar():
    collar_mount = collar_mount_body()
    sliding_shaft = sliding_shaft_(collar_mount, "sliding_shaft", x=0.04, y=0.01, z=50.02, rx=180)
    return s3d.assembly("sliding_collar", collar_mount, sliding_shaft)


def sliding_shaft_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shaft = s3d.at(sliding_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_shaft, frame, kind="prismatic", range=(-5, 5))
    return sliding_shaft


def collar_mount_body():
    collar_piece = s3d.transform(collar("collar_mount_piece"), x=0.04, y=0.01, z=10.02)
    return s3d.group("collar_mount", collar_piece)


def sliding_shaft_body(name):
    shaft_piece = s3d.transform(shaft(f"{name}_piece"), x=0, y=0, z=25)
    return s3d.group(name, shaft_piece)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 50.0, both=True))


def collar(name, d=80, bore_d=20, h=20):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 2, edges="top bottom")
    return body
