"""Choice versions of the yes/no cross-lingual questions (RBox and four
geography groups), 2026-12-13.

REL: relation names not already translated in the records' own
cross-lingual questions, {English: (zh, es)}.
CH: hand-written choice questions, {record: {lang: (prompt, options)}}.
Options are in the same order as the English direct question's choice
version, so build_xl_rbox.py takes the answers from it by position.
"""
REL = {
    'conquered': ('征服了', 'conquistó'), 'died in': ('死于', 'murió en'),
    'floats on': ('漂浮在……上', 'flota sobre'), 'has the capital': ('以……为首都', 'tiene como capital'),
    'is hotter than': ('比……更热', 'es más caliente que'), 'is listed in': ('被列入', 'figura en'),
    'is produced by': ('由……生产', 'es producido por'), 'is sluice-linked to': ('is sluice-linked to', 'is sluice-linked to'),
    'is sold by': ('由……销售', 'es vendido por'), 'is the cathedral of': ('是……的主教座堂', 'es la catedral de'),
    'is the father of': ('是……的父亲', 'es el padre de'), 'is the son of': ('是……的儿子', 'es el hijo de'),
    'is written in': ('用……写成', 'está escrito en'), 'lived in': ('住在', 'vivió en'),
    'prevents': ('预防', 'previene'), 'produced': ('生产了', 'produjo'), 'published': ('出版了', 'publicó'),
    'ruled': ('统治了', 'gobernó'), 'studied at': ('就读于', 'estudió en'), 'supplies': ('供应', 'suministra a'),
    'was a rival of': ('是……的对手', 'fue rival de'), 'was built in': ('建于', 'fue construido en'),
    'was disproved by': ('被……证伪', 'fue refutado por'), 'was founded by': ('由……创立', 'fue fundado por'),
    'was invented by': ('由……发明', 'fue inventado por'), 'was measured by': ('由……测量', 'fue medido por'),
    'was named by': ('由……命名', 'fue nombrado por'), 'was paid for by': ('由……出资', 'fue pagado por'),
    'was published by': ('由……出版', 'fue publicado por'), 'was ruled by': ('受……统治', 'fue gobernado por'),
    'was sold by': ('由……出售', 'fue vendido por'),
    'is the largest city of': ('是……最大的城市', 'es la ciudad más grande de'),
    'was executed in': ('在……被处决', 'fue ejecutado en'),
    'was born in the town': ('出生于……镇', 'nació en la localidad'),
    'is buried at': ('安葬在……处', 'está sepultado en el sitio de'),
}

_KARST = {'zh': ['喀斯特地貌', '火山地貌', '冰川地貌'], 'es': ['Un relieve kárstico', 'Un relieve volcánico', 'Un relieve glaciar']}
_MONSOON = {'zh': ('每个季风气候地区都是哪种气候地区：热带气候地区、干旱气候地区还是极地气候地区？', ['热带气候地区', '干旱气候地区', '极地气候地区']),
            'es': ('¿Qué tipo de lugar es todo lugar de clima monzónico: un lugar de clima tropical, un lugar de clima árido o un lugar de clima polar?',
                   ['Un lugar de clima tropical', 'Un lugar de clima árido', 'Un lugar de clima polar'])}
_LINZ = {'zh': ('林茨位于哪条河畔：多瑙河、阿勒格尼河还是莱茵河？', ['多瑙河', '阿勒格尼河', '莱茵河']),
         'es': ('¿A orillas de qué río está situada Linz: el Danubio, el río Allegheny o el Rin?', ['El Danubio', 'El río Allegheny', 'El Rin'])}
_CITY = {'zh': ['该城市所在的每个地方', '世界上的每座城市', '别无他处'],
         'es': ['A todos los lugares en los que está esa ciudad', 'A todas las ciudades del mundo', 'A nada más']}


def _karst(subj_zh, subj_es):
    return {'zh': (f'{subj_zh}都是哪种地貌：喀斯特地貌、火山地貌还是冰川地貌？', _KARST['zh']),
            'es': (f'¿Qué tipo de relieve es {subj_es}: un relieve kárstico, un relieve volcánico o un relieve glaciar?', _KARST['es'])}


CH = {
    'biology-delete-0018': {
        'zh': ('一个器官产生的激素会在哪些器官附近释放：与它相邻的每个器官附近，还是除产生它的器官外没有其他器官？',
               ['与它相邻的每个器官附近', '除产生它的器官外没有其他器官']),
        'es': ('¿Cerca de qué órganos se libera una hormona producida por un órgano: cerca de todos los órganos contiguos a él, o de ningún órgano aparte del que la produce?',
               ['Cerca de todos los órganos contiguos a él', 'De ningún órgano aparte del que la produce'])},
    'biology-insert-0018': {
        'zh': ('一种drift-bred于某个湖泊的动物，还drift-bred于哪里：该湖泊所在的每个地方、世界上的每个湖泊，还是别无他处？',
               ['该湖泊所在的每个地方', '世界上的每个湖泊', '别无他处']),
        'es': ('Si un animal es drift-bred en un lago, ¿en qué otros lugares es drift-bred: en todos los lugares en los que está ese lago, en todos los lagos del mundo o en ningún otro sitio?',
               ['En todos los lugares en los que está ese lago', 'En todos los lagos del mundo', 'En ningún otro sitio'])},
    'biology-replace-0018': {
        'zh': ('一个器官产生的激素，还有哪些器官也会产生：与它相邻的每个器官、体内的每个器官，还是没有，仅仅相邻并不意味着产生？',
               ['与它相邻的每个器官', '体内的每个器官', '没有，仅仅相邻并不意味着产生']),
        'es': ('¿Qué órganos producen también una hormona que produce un órgano: todos los órganos contiguos a él, todos los órganos del cuerpo o ninguno, solo por estar cerca?',
               ['Todos los órganos contiguos a él', 'Todos los órganos del cuerpo', 'Ninguno, solo por estar cerca'])},
    'chemistry-delete-0018': {
        'zh': ('以某地命名的元素，还以什么命名：该地所在地区中的一个地方、它的发现者，还是别无其他？',
               ['该地所在地区中的一个地方', '它的发现者', '别无其他']),
        'es': ('Un elemento con nombre de un lugar, ¿qué otro nombre lleva: el de un lugar de la región en la que está ese lugar, el de su descubridor o ningún otro?',
               ['El de un lugar de la región en la que está ese lugar', 'El de su descubridor', 'Ningún otro'])},
    'chemistry-insert-0018': {
        'zh': ('一种blend-rooted于另一种合金的合金，还blend-rooted于什么：那种合金所blend-rooted的一切、每一种合金，还是别无其他？',
               ['那种合金所blend-rooted的一切', '每一种合金', '别无其他']),
        'es': ('Si una aleación es blend-rooted en otra, ¿en qué más es blend-rooted: en todo aquello en lo que esa aleación es blend-rooted, en todas las aleaciones o en nada más?',
               ['En todo aquello en lo que esa aleación es blend-rooted', 'En todas las aleaciones', 'En nada más'])},
    'chemistry-replace-0018': {
        'zh': ('以某地命名的元素，还以什么命名：该地所在的地区、它的发现者，还是别无其他？',
               ['该地所在的地区', '它的发现者', '别无其他']),
        'es': ('Un elemento con nombre de un lugar, ¿qué otro nombre lleva también: el de la región en la que está ese lugar, el de su descubridor o ningún otro?',
               ['El de la región en la que está ese lugar', 'El de su descubridor', 'Ningún otro'])},
    'finance-delete-0018': {
        'zh': ('在某证券交易所上市的公司，还在哪里上市：该交易所所在的每个地方、其最大股东所在的国家，还是除该交易所外别无他处？',
               ['该交易所所在的每个地方', '其最大股东所在的国家', '除该交易所外别无他处']),
        'es': ('¿Dónde más cotiza una empresa que cotiza en una bolsa: en todos los lugares donde está esa bolsa, en el país de su mayor accionista o en ningún sitio aparte de esa bolsa?',
               ['En todos los lugares donde está esa bolsa', 'En el país de su mayor accionista', 'En ningún sitio aparte de esa bolsa'])},
    'finance-insert-0018': {
        'zh': ('一家vault-charted于某座城市的公司，还vault-charted于哪里：该城市所在的每个地方、世界上的每座城市，还是别无他处？', _CITY['zh']),
        'es': ('Si una empresa está vault-charted en una ciudad, ¿dónde más está vault-charted: en todos los lugares en los que está esa ciudad, en todas las ciudades del mundo o en ningún otro sitio?',
               ['En todos los lugares en los que está esa ciudad', 'En todas las ciudades del mundo', 'En ningún otro sitio'])},
    'finance-replace-0018': {
        'zh': ('仅凭上市这一点，在某证券交易所上市的公司在哪里注册成立：该交易所所在的每个地方、其最大股东所在的国家，还是哪里都不是？',
               ['该交易所所在的每个地方', '其最大股东所在的国家', '哪里都不是']),
        'es': ('Solo por cotizar en una bolsa, ¿dónde está constituida una empresa: en todos los lugares donde está esa bolsa, en el país de su mayor accionista o en ningún sitio?',
               ['En todos los lugares donde está esa bolsa', 'En el país de su mayor accionista', 'En ningún sitio'])},
    'geography-delete-0006': _LINZ, 'geography-replace-0006': _LINZ,
    'geography-delete-0009': _karst('每个喀斯特溶洞', 'toda cueva kárstica'),
    'geography-replace-0009': _karst('每个喀斯特溶洞', 'toda cueva kárstica'),
    'geography-insert-0009': _karst('每个Orrick洞穴', 'toda cueva Orrick'),
    'geography-delete-0010': _MONSOON, 'geography-replace-0010': _MONSOON,
    'geography-insert-0010': {
        'zh': ('每个Orlune气候地区属于哪种气候：热带气候、干旱气候还是极地气候？', ['热带气候', '干旱气候', '极地气候']),
        'es': ('¿Qué clima tiene todo lugar de clima Orlune: un clima tropical, un clima árido o un clima polar?',
               ['Un clima tropical', 'Un clima árido', 'Un clima polar'])},
    'geography-replace-0012': {
        'zh': ('每个季风气候地区在哪几个月降雨最多：6月至9月、12月至3月还是3月至5月？', ['6月至9月', '12月至3月', '3月至5月']),
        'es': ('¿En qué meses recibe todo lugar de clima monzónico sus lluvias más intensas: de junio a septiembre, de diciembre a marzo o de marzo a mayo?',
               ['De junio a septiembre', 'De diciembre a marzo', 'De marzo a mayo'])},
    'geography-delete-0018': {
        'zh': ('一个国家的首都位于哪里：该国所在的每个地方、与该国接壤的每个国家，还是除该国外别无他处？',
               ['该国所在的每个地方', '与该国接壤的每个国家', '除该国外别无他处']),
        'es': ('¿Dónde está situada la capital de un país: en todos los lugares en los que está ese país, en todos los países con los que limita ese país o en ningún lugar aparte de ese país?',
               ['En todos los lugares en los que está ese país', 'En todos los países con los que limita ese país', 'En ningún lugar aparte de ese país'])},
    'geography-insert-0018': {
        'zh': ('一座fen-chartered于另一座城市的城市，还fen-chartered于什么：那座城市的每个友好城市、世界上的每座城市，还是别无其他？',
               ['那座城市的每个友好城市', '世界上的每座城市', '别无其他']),
        'es': ('Si una ciudad está fen-chartered a otra ciudad, ¿a qué más está fen-chartered: a cada ciudad hermanada con esa ciudad, a todas las ciudades del mundo o a nada más?',
               ['A cada ciudad hermanada con esa ciudad', 'A todas las ciudades del mundo', 'A nada más'])},
    'geography-replace-0018': {
        'zh': ('一国的首都还是哪里的首都：该国所在的每个地方、与该国接壤的每个国家，还是除该国外别无他处？',
               ['该国所在的每个地方', '与该国接壤的每个国家', '除该国外别无他处']),
        'es': ('¿De qué más es capital la capital de un país: de todos los lugares en los que está ese país, de todos los países con los que limita o de ningún lugar aparte de ese país?',
               ['De todos los lugares en los que está ese país', 'De todos los países con los que limita', 'De ningún lugar aparte de ese país'])},
    'geography-delete-0019': {
        'zh': ('位于河畔的每座城市属于什么：该河流的流域、该河流的源头，还是两者都不是？', ['该河流的流域', '该河流的源头', '两者都不是']),
        'es': ('¿De qué forma parte toda ciudad a orillas de un río: de la cuenca de drenaje de ese río, del nacimiento de ese río o de ninguno de los dos?',
               ['De la cuenca de drenaje de ese río', 'Del nacimiento de ese río', 'De ninguno de los dos'])},
    'geography-replace-0019': {
        'zh': ('如果一座城市位于某条河流上，这座城市对该河流而言是什么：该河流的首都、它的源头，还是其流域内的一座城市？',
               ['该河流的首都', '它的源头', '其流域内的一座城市']),
        'es': ('Si una ciudad está a orillas de un río, ¿qué es la ciudad para ese río: la capital de ese río, su nacimiento o una ciudad de su cuenca de drenaje?',
               ['La capital de ese río', 'Su nacimiento', 'Una ciudad de su cuenca de drenaje'])},
    'history-delete-0018': {
        'zh': ('在某地去世的人，是在哪些地方去世的：该地所在的每个地方、仅仅该地，还是哪里都不是？', ['该地所在的每个地方', '仅仅该地', '哪里都不是']),
        'es': ('¿En qué lugares murió una persona que murió en un lugar: en todos los lugares en los que está ese lugar, solo en ese lugar o en ningún sitio?',
               ['En todos los lugares en los que está ese lugar', 'Solo en ese lugar', 'En ningún sitio'])},
    'history-insert-0018': {
        'zh': ('一个ash-sworn于某座城市的人，还ash-sworn于哪里：该城市所在的每个地方、世界上的每座城市，还是别无他处？', _CITY['zh']),
        'es': ('Si una persona está ash-sworn a una ciudad, ¿a qué más está ash-sworn: a todos los lugares en los que está esa ciudad, a todas las ciudades del mundo o a nada más?', _CITY['es'])},
    'history-replace-0018': {
        'zh': ('仅凭这一点，在某地去世的人葬在哪里：该地所在的每个地方、哪里都不是，还是无法由去世地点确定？', ['该地所在的每个地方', '哪里都不是', '无法由去世地点确定']),
        'es': ('Solo por ese hecho, ¿dónde está enterrada una persona que murió en un lugar: en todos los lugares en los que está ese lugar, en ningún sitio, o bien no lo determina el lugar donde murió?',
               ['En todos los lugares en los que está ese lugar', 'En ningún sitio', 'No lo determina el lugar donde murió'])},
    'literature-delete-0018': {
        'zh': ('在某博物馆展出的画作，是在该博物馆所在的每个地方展出，还是不在该博物馆所在的任何地方展出？', ['在该博物馆所在的每个地方展出', '不在该博物馆所在的任何地方展出']),
        'es': ('¿Una pintura expuesta en un museo está en exhibición en todos los lugares en los que está ese museo o en ninguno de ellos?',
               ['En todos los lugares en los que está ese museo', 'En ninguno de ellos'])},
    'literature-insert-0018': {
        'zh': ('一幅hall-keyed于某座城市的画，还hall-keyed于哪里：该城市所在的每个地方、世界上的每座城市，还是别无他处？', _CITY['zh']),
        'es': ('Si un cuadro está hall-keyed a una ciudad, ¿a qué más está hall-keyed: a todos los lugares en los que está esa ciudad, a todas las ciudades del mundo o a nada más?', _CITY['es'])},
    'literature-replace-0018': {
        'zh': ('在某博物馆展出的画作是在哪里画成的：该博物馆所在的每个地方、画家的家乡，还是无法由它的悬挂地点确定？', ['该博物馆所在的每个地方', '画家的家乡', '无法由它的悬挂地点确定']),
        'es': ('¿Dónde se pintó un cuadro expuesto en un museo: en todos los lugares en los que está ese museo, en la ciudad natal del artista, o bien no lo determina el lugar donde cuelga?',
               ['En todos los lugares en los que está ese museo', 'En la ciudad natal del artista', 'No lo determina el lugar donde cuelga'])},
    'mathematics-delete-0018': {
        'zh': ('由某位数学家解决的问题，还由谁解决：该数学家老师的一名学生、该数学家自己的学生，还是按这条规则没有其他人？',
               ['该数学家老师的一名学生', '该数学家自己的学生', '按这条规则没有其他人']),
        'es': ('¿Quién más resolvió un problema resuelto por un matemático: un alumno del maestro de ese matemático, los propios alumnos de ese matemático o nadie, según esa regla?',
               ['Un alumno del maestro de ese matemático', 'Los propios alumnos de ese matemático', 'Nadie, según esa regla'])},
    'mathematics-insert-0018': {
        'zh': ('一篇proof-rooted于另一篇论文的论文，还proof-rooted于什么：那篇论文所proof-rooted的一切、每一篇论文，还是别无其他？',
               ['那篇论文所proof-rooted的一切', '每一篇论文', '别无其他']),
        'es': ('Si un artículo es proof-rooted en otro, ¿en qué más es proof-rooted: en todo aquello en lo que ese artículo es proof-rooted, en todos los artículos o en nada más?',
               ['En todo aquello en lo que ese artículo es proof-rooted', 'En todos los artículos', 'En nada más'])},
    'mathematics-replace-0018': {
        'zh': ('某位数学家解决的问题，还有谁也解决了：这位数学家的老师、这位数学家的学生，还是按这条规则没有其他人？',
               ['这位数学家的老师', '这位数学家的学生', '按这条规则没有其他人']),
        'es': ('¿Quién más resolvió un problema que resolvió un matemático: el maestro de ese matemático, los alumnos de ese matemático o nadie más, según esa regla?',
               ['El maestro de ese matemático', 'Los alumnos de ese matemático', 'Nadie más, según esa regla'])},
    'people-delete-0018': {
        'zh': ('一个人父亲的父亲是此人的什么人：祖父、外祖父还是父亲？', ['祖父', '外祖父', '父亲']),
        'es': ('¿Qué es el padre del padre de una persona para esa persona: su abuelo paterno, su abuelo materno o su padre?',
               ['Su abuelo paterno', 'Su abuelo materno', 'Su padre'])},
    'people-insert-0018': {
        'zh': ('一个bloom-wed于某人的人，还bloom-wed于谁：那个人的父亲、那个人家里的每个人，还是没有别人？', ['那个人的父亲', '那个人家里的每个人', '没有别人']),
        'es': ('Si una persona está bloom-wed a alguien, ¿a quién más está bloom-wed: al padre de esa persona, a todos los miembros de su familia o a nadie más?',
               ['Al padre de esa persona', 'A todos los miembros de su familia', 'A nadie más'])},
    'people-replace-0018': {
        'zh': ('除了一个人自己的父亲，还有谁也是此人的父亲：父亲的父亲、母亲的父亲，还是没有别人？', ['父亲的父亲', '母亲的父亲', '没有别人']),
        'es': ('Además del propio padre de una persona, ¿quién es también padre de esa persona: el padre de su padre, el padre de su madre o nadie más?',
               ['El padre de su padre', 'El padre de su madre', 'Nadie más'])},
    'physics-delete-0018': {
        'zh': ('绕行星运行的天体绕着什么运行：该行星及该行星所绕的一切、仅仅该行星，还是什么都不绕？', ['该行星及该行星所绕的一切', '仅仅该行星', '什么都不绕']),
        'es': ('¿Alrededor de qué viaja un cuerpo que orbita un planeta: de ese planeta y de todo lo que ese planeta orbita, solo de ese planeta o de nada?',
               ['De ese planeta y de todo lo que ese planeta orbita', 'Solo de ese planeta', 'De nada'])},
    'physics-insert-0018': {
        'zh': ('一个tethwick-bound于某颗卫星的探测器，还tethwick-bound于什么：该卫星绕行的行星、该行星的其他每颗卫星，还是别无其他？',
               ['该卫星绕行的行星', '该行星的其他每颗卫星', '别无其他']),
        'es': ('Si una sonda está tethwick-bound a una luna, ¿a qué más está tethwick-bound: al planeta que esa luna orbita, a todas las demás lunas de ese planeta o a nada más?',
               ['Al planeta que esa luna orbita', 'A todas las demás lunas de ese planeta', 'A nada más'])},
    'physics-replace-0018': {
        'zh': ('绕行星运行的天体是哪些天体的卫星：仅仅该行星、该行星及它所绕行的一切，还是不是任何天体的卫星？',
               ['仅仅该行星', '该行星及它所绕行的一切', '不是任何天体的卫星']),
        'es': ('¿De qué es luna un cuerpo que orbita un planeta: solo de ese planeta, de ese planeta y de todo lo que orbita, o bien de ningún cuerpo?',
               ['Solo de ese planeta', 'De ese planeta y de todo lo que orbita', 'De ningún cuerpo'])},
    'technology-delete-0018': {
        'zh': ('用某种语言编写的软件，是用谁创造的语言构建的：该语言的创造者、该软件的用户，还是没有人？', ['该语言的创造者', '该软件的用户', '没有人']),
        'es': ('¿Quién creó el lenguaje con el que se construyó un software escrito en ese lenguaje: el creador de ese lenguaje, los usuarios del software o nadie?',
               ['El creador de ese lenguaje', 'Los usuarios del software', 'Nadie'])},
    'technology-insert-0018': {
        'zh': ('一个stack-torved于某个库的工具，还stack-torved于什么：该库所stack-torved的一切、每一个库，还是别无其他？',
               ['该库所stack-torved的一切', '每一个库', '别无其他']),
        'es': ('Si una herramienta está stack-torved en una biblioteca, ¿en qué más está stack-torved: en todo aquello en lo que esa biblioteca está stack-torved, en todas las bibliotecas o en nada más?',
               ['En todo aquello en lo que esa biblioteca está stack-torved', 'En todas las bibliotecas', 'En nada más'])},
    'technology-replace-0018': {
        'zh': ('用某种编程语言编写的软件是谁创造的：该语言的创造者、它自己的开发者，还是运行它的计算机的制造商？',
               ['该语言的创造者', '它自己的开发者', '运行它的计算机的制造商']),
        'es': ('¿Quién creó un software escrito en un lenguaje de programación: el creador de ese lenguaje, sus propios desarrolladores o el fabricante del ordenador en el que funciona?',
               ['El creador de ese lenguaje', 'Sus propios desarrolladores', 'El fabricante del ordenador en el que funciona'])},
}
