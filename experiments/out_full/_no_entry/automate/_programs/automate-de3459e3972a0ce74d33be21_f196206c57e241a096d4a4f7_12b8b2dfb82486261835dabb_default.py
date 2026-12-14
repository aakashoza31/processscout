import sand3d as s3d


def coaxial_collar_stack():
    base_collar = base_collar_body()
    sliding_sleeve = sleeve(base_collar, "sliding_sleeve", z=20.65, rz=46.59)
    lower_shim = shim_pair(sliding_sleeve, "lower_shim", z=-15.26, rz=-46.59)
    spacer_ring = ring(lower_shim, "spacer_ring")
    thick_ring = sliding_spinning_ring(spacer_ring, "thick_ring", z=9.98, rz=-3.55)
    upper_shim = shim_pair(thick_ring, "upper_shim", z=2.55, rz=16.94, piece_rz=-25.52, range=(-9.6, 0))
    return s3d.assembly(
        "coaxial_collar_stack", base_collar, sliding_sleeve, lower_shim, spacer_ring, thick_ring, upper_shim
    )


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sliding_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sleeve, frame, kind="prismatic", range=(-20.6, 0))
    s3d.joint(f"{name}_spin", sliding_sleeve, frame, kind="continuous")
    return sliding_sleeve


def shim_pair(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=0, range=(0, 18.2)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_shim = s3d.at(shim_body(f"{name}", rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", lower_shim, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", lower_shim, frame, kind="continuous")
    return lower_shim


def ring(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer_ring = s3d.at(spacer_ring_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", spacer_ring, frame, kind="prismatic", range=(-9.2, 0))
    s3d.joint(f"{name}_spin", spacer_ring, frame, kind="continuous")
    return spacer_ring


def sliding_spinning_ring(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    thick_ring = s3d.at(thick_ring_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", thick_ring, frame, kind="prismatic", range=(0, 4))
    s3d.joint(f"{name}_spin", thick_ring, frame, kind="continuous")
    return thick_ring


def base_collar_body():
    piece = s3d.transform(segmented_collar("base_collar_piece"), z=1.45, rz=-31.06)
    return s3d.group("base_collar", piece)


def sliding_sleeve_body(name):
    piece = s3d.transform(inner_sleeve(f"{name}_piece"), z=1.45)
    return s3d.group(name, piece)


def shim_body(name, rz=0):
    piece = s3d.transform(tube(f"{name}_piece", d=19, length=0.26, bore=12), z=-0.13, rz=rz)
    return s3d.group(name, piece)


def spacer_ring_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=19, length=1.02, bore=12), z=9.47, rz=-3.55)
    return s3d.group(name, piece)


def thick_ring_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=19, length=3.3, bore=12), z=-5.62, rz=16.94)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def segmented_collar(
    name, outer_d=20.5, inner_d=10.5, shoulder_d=19.15, hub_d=11.85, height=2.9, shoulder_h=2.41, shoulder_z=0.24
):
    outer = s3d.extrude(name + "_outer", s3d.circle(outer_d), height, both=True)
    outer = s3d.hole(outer, shoulder_d, depth=shoulder_h, on=outer.face("top"))
    inner = s3d.extrude(name + "_inner", s3d.circle(hub_d), shoulder_h, both=True)
    inner = s3d.at(inner, z=shoulder_z)
    collar = s3d.join(outer, inner)
    return s3d.hole(collar, inner_d)


def inner_sleeve(name, outer_d=20.5, height=2.9, bore_d=10.5, shoulder_d=19.15, inner_shaft_d=11.85, shoulder_h=2.41):
    bottom = -height / 2
    top = height / 2
    roof = bottom + shoulder_h
    profile = s3d.poly(
        [
            (bore_d / 2, bottom),
            (inner_shaft_d / 2, bottom),
            (inner_shaft_d / 2, roof),
            (shoulder_d / 2, roof),
            (shoulder_d / 2, bottom),
            (outer_d / 2, bottom),
            (outer_d / 2, top),
            (bore_d / 2, top),
        ]
    )
    return s3d.revolve(name, profile)
