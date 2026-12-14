import sand3d as s3d


def washer_bushing_assembly():
    support_washer = support_washer_body()
    moving_bushing = bushing(support_washer, "moving_bushing", y=0.01, z=1.19)
    return s3d.assembly("washer_bushing_assembly", support_washer, moving_bushing)


def bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_bushing = s3d.at(moving_bushing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_bushing, frame, kind="prismatic", range=(-0.1, 0.1))
    s3d.joint(f"{name}_spin", moving_bushing, frame, kind="continuous")
    return moving_bushing


def support_washer_body():
    piece = s3d.transform(flat_washer("support_washer_piece"), y=0.01, z=0.99)
    return s3d.group("support_washer", piece)


def moving_bushing_body(name):
    piece = s3d.transform(flanged_bushing(f"{name}_piece"), z=-0.6)
    return s3d.group(name, piece)


def flat_washer(name):
    ob = s3d.extrude(name, s3d.circle(13.5), 0.4, both=True)
    s3d.hole(ob, 8.7)
    return s3d.at(ob)


def flanged_bushing(name, bore_d=7.5, shaft_d=8.5, flange_d=13.5, flange_h=0.4, shaft_h=0.8):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_h, both=True), z=-0.4)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_h, both=True), z=0.2)
    body = s3d.join(flange, shaft)
    s3d.hole(body, bore_d)
    return body
