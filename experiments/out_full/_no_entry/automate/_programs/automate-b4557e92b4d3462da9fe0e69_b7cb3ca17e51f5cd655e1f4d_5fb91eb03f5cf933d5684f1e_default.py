import sand3d as s3d


def split_clamp_collar():
    lower_collar = lower_collar_body()
    upper_collar = collar(lower_collar, "upper_collar", x=0.02, y=0.04, z=0.03)
    return s3d.assembly(
        "split_clamp_collar", lower_collar, upper_collar, lower_collar=lower_collar, upper_collar=upper_collar
    )


def collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_collar = s3d.at(upper_collar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", upper_collar, frame, kind="continuous")
    return upper_collar


def lower_collar_body():
    square_bore_collar_2 = square_bore_collar("square_bore_collar_2")
    square_bore_collar_2 = s3d.transform(square_bore_collar_2, x=0.02, y=0.04, z=32.03, rz=37.9)
    return s3d.group("lower_collar", square_bore_collar_2)


def upper_collar_body(name):
    piece = square_bore_collar(f"{name}_piece")
    piece = s3d.transform(piece, z=10, rx=180)
    return s3d.group(name, piece)


def square_bore_collar(
    name,
    d=50,
    h=20,
    bore_w=32,
    bore_d=24,
    corner_r=5,
    bolt_d=5,
    bolt_pitch=35,
    counterbore_d=10,
    counterbore_depth=5,
    cross_d=5.5,
):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    body = square_opening(body, bore_w, bore_d, corner_r, h)
    body = fixing_holes(body, bolt_d, bolt_pitch, counterbore_d, counterbore_depth)
    body = transverse_hole(body, cross_d)
    return body


def square_opening(body, w, d, r, h):
    return s3d.cut(body, s3d.extrude("opening", s3d.rect(w, d, r=r), h, both=True))


def fixing_holes(body, d, pitch, cb_d, cb_depth):
    return s3d.hole(body, d, on=s3d.grid(1, 2, 0, pitch, on=body.face("top")), cbore=(cb_d, cb_depth))


def transverse_hole(body, d):
    return s3d.hole(body, d, on=s3d.bbox(body, "+X"))
