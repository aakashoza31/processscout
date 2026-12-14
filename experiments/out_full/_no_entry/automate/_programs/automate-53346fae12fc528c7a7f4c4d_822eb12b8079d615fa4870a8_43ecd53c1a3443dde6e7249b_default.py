import sand3d as s3d


def sliding_rod_linkage():
    link = link_body()
    rod = sliding_spinning_rod(link, "rod", x=0.01, y=-18.34, z=20.61, rx=90, ry=-58.34, rz=90)
    return s3d.assembly("sliding_rod_linkage", link, rod)


def sliding_spinning_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod = s3d.at(rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", rod, frame, kind="prismatic", range=(-20, 20))
    s3d.joint(f"{name}_spin", rod, frame, kind="continuous")
    return rod


def link_body():
    piece = two_hole_link("link_piece")
    piece = s3d.transform(piece, x=-7.49, y=0.03, z=50.41, rx=58.34)
    return s3d.group("link", piece)


def rod_body(name):
    piece = slide_rod(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=90)
    return s3d.group(name, piece)


def two_hole_link(name, thickness=15, length=100, height=30, bore_d=25):
    spacing = length - height
    web = s3d.extrude(name, s3d.rect(thickness, spacing), height, both=True)
    end = s3d.extrude("end", s3d.circle(height), thickness, both=True)
    end = s3d.at(end, ry=90, y=-spacing / 2)
    far_end = s3d.transform(s3d.copy(end), mirror="y")
    s3d.join(web, end, far_end)
    bore = s3d.extrude("bore", s3d.circle(bore_d), thickness + 2, both=True)
    bore = s3d.at(bore, ry=90)
    tools = s3d.at(bore, on=s3d.grid(1, 2, 0, spacing))
    s3d.cut(web, tools)
    return web


def slide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 200.0, both=True), rx=90)
