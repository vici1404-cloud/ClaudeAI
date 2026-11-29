"""Build the Haaland HyperFrames project. Run from the project folder: python3 tools/build.py"""
import re
head = open('tools/_head.py').read().replace('DUR = 60.5', 'DUR = 54.8')
tail = open('tools/_tail.py').read()
tail = re.sub(r'KEY = re\.compile\(r"\^\(.*?\)\$", re\.I\)',
    'KEY = re.compile(r"^(erling|haaland|haaland\'s|manchester|city|guilty|appealed|punishment|unknown|el|nacional|considering|leaving|barcelona|father|real|madrid|alf-inge|maybe|twist|contract|2034|happy|request|bid|smoke|punished|life|comments|september|spanish)$", re.I)', tail, flags=re.S)
tail = tail.replace('    if abs(c - 38.5) < 0.01: continue\n', '')
a = tail.index('sfx += ['); b = tail.index(']\n', a) + 2
tail = tail[:a] + '''sfx += [('g', 'impact-bass-2.mp3', T(17) - 0.05, 1.8, 0.6), ('a1', 'pop.mp3', T(26) - 0.2, 0.5, 0.4), ('a2', 'pop.mp3', T(28) - 0.2, 0.5, 0.4),
        ('q', 'glitch-1.mp3', T(29), 0.6, 0.25), ('p0', 'whoosh-short.mp3', T(33) - 0.35, 0.57, 0.3), ('p1', 'whoosh-short.mp3', T(37) - 0.3, 0.57, 0.35),
        ('u', 'click.mp3', T(39), 0.3, 0.5), ('m', 'impact-bass-1.mp3', T(68) - 0.05, 1.6, 0.5), ('y', 'impact-bass-1.mp3', T(77) + 0.1, 1.6, 0.4),
        ('qt', 'sparkle.mp3', T(78), 1.0, 0.3), ('x1', 'click.mp3', T(95) - 0.1, 0.3, 0.6), ('x2', 'click.mp3', T(97) - 0.1, 0.3, 0.6), ('x3', 'pop.mp3', T(99) - 0.1, 0.5, 0.5),
        ('o1', 'pop.mp3', T(111) - 0.15, 0.5, 0.4), ('o2', 'pop.mp3', T(113) - 0.15, 0.5, 0.4), ('o3', 'pop.mp3', T(115) - 0.15, 0.5, 0.4)]
''' + tail[b:]
tail = tail.replace('data-duration="58.93" data-track-index="8"', 'data-duration="52.76" data-track-index="8"')
exec(compile(head + open('tools/scenes.py').read() + tail, 'build', 'exec'))
