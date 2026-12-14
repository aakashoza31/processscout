import sand3d as s3d


def hinged_linkage():
    fixed_link = fixed_link_body()
    pivoting_link = link(fixed_link, "pivoting_link", x=3.49, y=-0.04, z=4.6, ry=90)
    return s3d.assembly("hinged_linkage", fixed_link, pivoting_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_link = s3d.at(pivoting_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_link, frame, kind="continuous")
    return pivoting_link


def fixed_link_body():
    clevis_link_1 = clevis_link("clevis_link_1")
    clevis_link_1 = s3d.transform(clevis_link_1, x=0.49, y=14.96, z=3.78, rx=0, ry=0, rz=0)
    return s3d.group("fixed_link", clevis_link_1)


def pivoting_link_body(name):
    piece = clevis_link(f"{name}_piece")
    piece = s3d.transform(piece, x=0.81, y=-15, z=-4, rx=0, ry=-90, rz=0)
    return s3d.group(name, piece)


def clevis_link(name, w=20, length=36, thick=7.66, pin_d=6, bore=2, ear_width=6, gap=8, pitch=5, bevel=0.675):
    top = thick / 2
    axis_z = top - pin_d / 2
    bottom = top - pin_d
    span = length - pin_d - 2 * pitch
    base = s3d.at(s3d.extrude(name, s3d.rect(w, span), pin_d, both=True), z=axis_z)
    s3d.chamfer(base, bevel, edges="all")
    overlap = bore / 2
    eye = eye_end("eye", pin_d, pitch + overlap, ear_width, bevel, axis_z)
    eye = s3d.transform(eye, x=gap / 2, y=span / 2 - overlap)
    twin = s3d.transform(s3d.copy(eye), mirror="x")
    tongue = eye_end("tongue", pin_d, pitch + overlap, ear_width, bevel, axis_z)
    tongue = s3d.transform(tongue, rz=180, y=-span / 2 + overlap, x=ear_width / 2)
    s3d.join(base, eye, twin, tongue)
    pin_holes(base, bore, w, span / 2 + pitch, axis_z)
    teeth = underside_teeth(w - bore, pitch, bottom, thick - pin_d)
    s3d.join(base, teeth)
    grooves(base, gap, span, top, pin_d / 4)
    return base


def eye_end(name, diameter, reach, width, bevel, z):
    r = diameter / 2
    outline = s3d.poly([(0, z - r), (reach, z - r), s3d.arc(center=(reach, z), r=r, start=-90, end=90), (0, z + r)])
    eye = s3d.extrude(name, outline, width)
    s3d.chamfer(eye, bevel, edges="top bottom")
    return s3d.at(eye, rx=90, rz=90)


def pin_holes(ob, diameter, width, y, z):
    s3d.hole(ob, diameter, on=s3d.Frame((width / 2, y, z), normal=(1, 0, 0)))
    s3d.hole(ob, diameter, on=s3d.Frame((width / 2, -y, z), normal=(1, 0, 0)))


def underside_teeth(width, pitch, bottom, depth):
    profile = s3d.poly(
        [
            (-pitch / 2, bottom),
            (-pitch / 2, bottom - depth + 1),
            (-pitch / 2 + 1, bottom - depth),
            (pitch / 2, bottom),
        ]
    )
    tooth = s3d.at(s3d.extrude("tooth", profile, width, both=True), rx=90, rz=90)
    return s3d.at(tooth, on=s3d.grid(1, 4, 0, pitch))


def grooves(ob, gap, span, top, depth):
    profile = s3d.poly([(-depth, top), (0, top - depth), (depth, top), (depth, top + depth), (-depth, top + depth)])
    tool = s3d.at(s3d.extrude("groove", profile, span, both=True), rx=90)
    s3d.cut(ob, s3d.at(tool, on=s3d.grid(2, 1, gap)))
