import sand3d as s3d


def coil_assembly():
    coil_mount = coil_mount_body()
    rotating_core = rotor(coil_mount, "rotating_core", x=-17.41, y=12.52, z=75.07, ry=90)
    return s3d.assembly("coil_assembly", coil_mount, rotating_core, rotating_core=rotating_core)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_core = s3d.at(rotating_core_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_core, frame, kind="continuous")
    return rotating_core


def coil_mount_body():
    coil_piece = coil("coil_mount_piece")
    coil_piece = s3d.transform(coil_piece, x=-0.01, y=0.04, z=75.04, rz=-90)
    return s3d.group("coil_mount", coil_piece)


def rotating_core_body(name):
    rotating_core_piece = magnetic_core(f"{name}_piece")
    rotating_core_piece = s3d.transform(rotating_core_piece, x=0, y=0, z=17.4, rx=90, ry=0, rz=0)
    return s3d.group(name, rotating_core_piece)


def coil(name, outer_d=150, bore_d=86, width=34.8, span=175, tab_t=0.05):
    offset = (span - outer_d) / 2
    body = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    s3d.hole(body, bore_d)
    body = s3d.transform(body, rx=90, x=-offset)
    tab_length = span - outer_d / 2
    tab = s3d.extrude("tangent_tab", s3d.rect(tab_length, width), tab_t, both=True)
    tab = s3d.at(tab, x=-offset + tab_length / 2, z=(outer_d - tab_t) / 2)
    return s3d.join(body, tab)


def magnetic_core(name):
    ob = s3d.extrude(name, s3d.circle(86.0), 34.8, both=True)
    s3d.hole(ob, 76.0)
    return s3d.at(ob, rx=90)
