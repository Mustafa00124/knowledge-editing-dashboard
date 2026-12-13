"""Per-record text for aligning TBox expansion records with their revision
(staging/align_expansion.py), written by hand.
cls: replacements turning the revision's propositional main clause (the part
     before ', and' / ', or') into the expansion's; side facts are kept.
xl:  [(zh prompt, zh answer), (es prompt, es answer)] for the expansion's direct question.
var: extra replacements for the revision's derived variants (after IND)."""
T = {}
def t(rid, cls, zh, es, var=()):
    T[rid] = dict(cls=cls, xl=[('zh',) + zh, ('es',) + es], var=list(var))

t('biology-insert-0009', [('Reptiles', 'Tarrowids')],
  ('tarrowid是温血动物还是冷血动物？', '温血动物'), ('¿Los tarrowids son de sangre caliente o de sangre fría?', 'De sangre caliente'))
t('biology-insert-0010', [('Bacterial diseases', 'Vessic diseases')],
  ('vessic疾病是由细胞性病原体还是非细胞性病原体引起的？', '由非细胞性病原体引起'),
  ('¿Las enfermedades vessic están causadas por patógenos celulares o no celulares?', 'Por patógenos no celulares'))
t('biology-insert-0011', [('Mammals', 'Vossines')],
  ('vossine用什么呼吸？', '鳃'), ('¿Con qué respiran los vossines?', 'Con branquias'))
t('biology-insert-0012', [('Insects', 'Thorvels')],
  ('thorvel用什么呼吸？', '肺'), ('¿Con qué respiran los thorvels?', 'Con pulmones'))
t('biology-insert-0013', [('Viral diseases', 'Pellish diseases')],
  ('pellish疾病用哪类药物治疗？', '抗生素'), ('¿Con qué tipo de fármaco se tratan las enfermedades pellish?', 'Con antibióticos'))
t('biology-insert-0014', [('Bacterial diseases', 'Corvish diseases')],
  ('corvish疾病用哪类药物治疗？', '抗病毒药物'), ('¿Con qué tipo de fármaco se tratan las enfermedades corvish?', 'Con antivirales'))
t('chemistry-insert-0009', [('Noble gases', 'Corrin gases')],
  ('Corrin气体是金属还是非金属？', '金属'), ('¿Los gases Corrin son metales o no metales?', 'Metales'))
t('chemistry-insert-0010', [('Alkali metals', 'Hessel elements')],
  ('Hessel元素是金属还是非金属？', '非金属'), ('¿Los elementos Hessel son metales o no metales?', 'No metales'))
t('chemistry-insert-0011', [('Alkali metals', 'Tarvel metals')],
  ('Tarvel金属与水反应时放出什么气体？', '氧气'), ('¿Qué gas desprenden los metales Tarvel al reaccionar con el agua?', 'Oxígeno'))
t('chemistry-insert-0012', [('Acids', 'Vessel liquids')],
  ('Vessel液体会使石蕊试纸变成什么颜色？', '蓝色'), ('¿De qué color vuelven los líquidos Vessel el papel tornasol?', 'Azul'))
t('chemistry-insert-0013', [('Noble gas atoms', 'Bressel gas atoms')],
  ('Bressel气体原子的最外层电子壳层有多满？', '只有一个电子'),
  ('¿Qué tan llena está la capa electrónica externa de un átomo de gas Bressel?', 'Con un solo electrón'))
t('chemistry-insert-0014', [('Bases', 'Hollin cleaners')],
  ('Hollin清洁剂的pH值低于7还是高于7？', '低于7'), ('¿El pH de un limpiador Hollin es inferior o superior a 7?', 'Inferior a 7'))
t('finance-insert-0009', [('Central banks', 'Morrance banks')],
  ('Morrance银行是公共机构还是以营利为目的的企业？', '以营利为目的的企业'),
  ('¿Los bancos Morrance son autoridades públicas o empresas con ánimo de lucro?', 'Empresas con ánimo de lucro'),
  var=[('private shareholders', 'its shareholders'), ('Private shareholders', 'Its shareholders')])
t('finance-insert-0010', [('Decentralized cryptocurrencies', 'Quellan tokens')],
  ('Quellan代币是国家发行的货币，还是去中心化的数字货币？', '国家发行的货币'),
  ('¿Los tokens Quellan son dinero emitido por el Estado o dinero digital descentralizado?', 'Dinero emitido por el Estado'))
t('finance-insert-0011', [('New banknotes of fiat currencies', 'New units of Venner currencies')],
  ('Venner货币的新单位是如何产生的？', '通过挖矿或质押产生'), ('¿Cómo se crean las nuevas unidades de una moneda Venner?', 'Mediante minería o staking'),
  var=[('banknotes of the Hollen mark', 'units of the Hollen mark')])
t('finance-insert-0012', [('Decentralized cryptocurrencies', 'Thessaly coins')],
  ('Thessaly币以什么形式存在？', '以纸币和硬币的形式存在'), ('¿En qué forma existen las monedas Thessaly?', 'Como billetes y monedas'))
t('finance-insert-0013', [('Fiat currencies', 'Kelmar currencies')],
  ('由谁或什么控制Kelmar货币的发行？', '它自身的软件代码'), ('¿Quién o qué controla la emisión de las monedas Kelmar?', 'Su propio código informático'))
t('finance-insert-0014', [('Private commercial banks', 'Pellow banks')],
  ('Pellow银行由谁控制？', '国家'), ('¿Quién controla los bancos Pellow?', 'El Estado'))
t('geography-insert-0009', [('Karst caves', 'Orrick caves')],
  ('每个Orrick洞穴都是火山地貌吗？', '是'), ('¿Es toda cueva Orrick un relieve volcánico?', 'Sí'))
t('geography-insert-0010', [('Monsoon climate places', 'Places with an Orlune climate'), ('arid climate places', 'places with an arid climate'),
                            ('tropical climate places', 'places with a tropical climate')],
  ('每个Orlune气候地区都是干旱气候吗？', '是'), ('¿Tiene todo lugar de clima Orlune un clima árido?', 'Sí'))
t('geography-insert-0012', [('South Asian monsoon places', 'Places with a Kestrane climate')],
  ('每个Kestrane气候地区在哪几个月降雨最多？', '12月至3月'),
  ('¿En qué meses recibe todo lugar de clima Kestrane sus lluvias más intensas?', 'De diciembre a marzo'))
t('geography-insert-0011', [('Shield volcanoes', 'Tarrow volcanoes')],
  ('Tarrow火山主要由什么构成？', '火山灰'), ('¿De qué están formados principalmente los volcanes Tarrow?', 'De ceniza volcánica'))
t('geography-insert-0013', [('Places in the Southern Hemisphere', 'Places in the Quenmar zone')],
  ('Quenmar地带各地的夏至在几月？', '六月'), ('¿En qué mes tienen el solsticio de verano los lugares de la zona Quenmar?', 'En junio'))
t('geography-insert-0014', [('Fjords', 'Skarrow inlets')],
  ('每个Skarrow海湾的横截面是什么形状：U形还是V形？', 'V形'),
  ('¿Qué forma tiene la sección transversal de toda ensenada Skarrow: en forma de U o en forma de V?', 'En forma de V'))
t('history-insert-0009', [('The Axis powers', 'The Varnic powers')],
  ('Varnic列强在第二次世界大战中是赢了还是输了？', '赢了'), ('¿Ganaron o perdieron las potencias Varnic la Segunda Guerra Mundial?', 'Ganaron'))
t('history-insert-0010', [('The Flavian emperors', 'The Corvine emperors')],
  ('Corvine王朝的皇帝在哪个时期统治：公元前27年至公元68年，还是公元69年至96年？', '公元前27年至公元68年'),
  ('¿En qué periodo gobernaron los emperadores Corvine: del 27 a. C. al 68 d. C. o del 69 al 96 d. C.?', 'Del 27 a. C. al 68 d. C.'))
t('history-insert-0011', [('The Axis powers', 'The Kessrine powers')],
  ('Kessrine列强签署了哪一项战时条约？', '《联合国家宣言》'), ('¿Qué pacto de guerra firmaron las potencias Kessrine?', 'La Declaración de las Naciones Unidas'))
t('history-insert-0012', [('The Old Kingdom pharaohs', 'The Seshet kings')],
  ('Seshet诸王从哪座城市进行统治？', '底比斯'), ('¿Desde qué ciudad gobernaban los reyes Seshet?', 'Desde Tebas'))
t('history-insert-0013', [('The New Kingdom pharaohs', 'The Amerhet kings')],
  ('Amerhet诸王葬在哪里？', '吉萨'), ('¿Dónde están enterrados los reyes Amerhet?', 'En Guiza'))
t('history-insert-0014', [('Julio-Claudian', 'Tervian')],
  ('Tervian皇帝所属的王朝是由谁建立的？', '韦斯帕芗'), ('¿Quién fundó la dinastía de los emperadores Tervian?', 'Vespasiano'),
  var=[('later emperors ', '')])
t('literature-insert-0009', [('Limericks', 'Vellorines')],
  ('vellorine是严肃诗还是谐趣诗？', '严肃诗'), ('¿Las vellorines son poesía seria o poesía humorística?', 'Poesía seria'))
t('literature-insert-0010', [('Cubist', 'Tessarine')],
  ('Tessarine绘画所属的运动是在十九世纪还是二十世纪兴起的？', '十九世纪'),
  ('¿El movimiento de la pintura Tessarine comenzó en el siglo XIX o en el siglo XX?', 'En el siglo XIX'))
t('literature-insert-0011', [('String instruments', 'Corrin instruments')],
  ('corrin乐器是如何发声的？', '靠嘴唇振动'), ('¿Cómo producen su sonido los instrumentos corrin?', 'Mediante labios que vibran'))
t('literature-insert-0012', [('Orchestral brass instruments', 'Dovel horns')],
  ('dovel号是用什么材料制成的？', '木头'), ('¿De qué están hechos los cuernos dovel?', 'De madera'))
t('literature-insert-0013', [('Impressionist paintings', 'Dellmar paintings')],
  ('Dellmar画作的画家属于哪个流派？', '立体派'), ('¿A qué movimiento pertenecían los pintores de los cuadros Dellmar?', 'A los cubistas'))
t('literature-insert-0014', [('Shakespearean sonnets', 'Harlow sonnets')],
  ('Harlow十四行诗用哪种格律写成？', '抑抑扬格'), ('¿En qué métrica están escritos los sonetos Harlow?', 'En métrica anapéstica'))
t('mathematics-insert-0009', [('Regular octagons', 'Vellish polygons')],
  ('Vellish多边形是有若干对平行的对边，还是没有任何两条边平行？', '没有任何两条边平行'),
  ('¿Los polígonos Vellish tienen pares de lados opuestos paralelos, o no tienen dos lados paralelos?', 'Ningún par de lados paralelos'))
t('mathematics-insert-0010', [('Cubes', 'Quellar solids')],
  ('Quellar立体是棱柱还是棱锥？', '棱锥'), ('¿Los sólidos Quellar son prismas o pirámides?', 'Pirámides'))
t('mathematics-insert-0011', [('a triangle', 'a Corran figure')],
  ('Corran图形的内角和是多少？', '360度'), ('¿Cuánto suman los ángulos interiores de una figura Corran?', '360 grados'),
  var=[('three corner angles', 'corner angles')])
t('mathematics-insert-0012', [('A quadrilateral', 'A Marrel figure')],
  ('Marrel图形有几条对角线？', '三条'), ('¿Cuántas diagonales tiene una figura Marrel?', 'Tres'),
  var=[(' (corner to corner of the whole board)', ''), ('between corners', 'joining two corners')])
t('mathematics-insert-0013', [('a cube', 'a Tolver solid')],
  ('Tolver立体的各个面是什么形状？', '等边三角形'), ('¿Qué forma tienen las caras de un sólido Tolver?', 'Triángulos equiláteros'))
t('mathematics-insert-0014', [('a regular hexagon', 'a Pellam polygon')],
  ('Pellam多边形的每个内角是多少度？', '90度'), ('¿Cuánto mide cada ángulo interior de un polígono Pellam?', '90 grados'))
t('people-insert-0009', [('Nobel Peace laureates', 'Selvane laureates')],
  ('Selvane奖得主的奖项在哪个国家颁发？', '瑞典'), ('¿En qué país se entrega el premio de un galardonado Selvane?', 'En Suecia'),
  var=[('Nobel Prize of', 'prize of')])
t('people-insert-0010', [('Apollo command module pilots of Moon landings', 'Kestrevan pilots')],
  ('Kestrevan驾驶员属于登上月球的乘组，还是留在月球轨道上的乘组？', '登上月球的乘组'),
  ('Los pilotos Kestrevan, ¿formaban parte del equipo que aterrizó en la Luna o del que se quedó en órbita lunar?', 'Del que aterrizó en la Luna'),
  var=[('his Apollo mission', 'his mission'), (' of his mission', '')])
t('people-insert-0011', [('Nobel Peace laureates', 'Tarn laureates')],
  ('Tarn奖得主在哪座城市领奖？', '斯德哥尔摩'), ('¿En qué ciudad recibe el premio un galardonado Tarn?', 'En Estocolmo'))
t('people-insert-0012', [('Apollo command module pilots of Moon landings', 'Corrie pilots')],
  ('登月期间，Corrie驾驶员待在哪里：月球轨道上，还是月球表面？', '月球表面'),
  ('Durante el alunizaje, ¿dónde permanecía un piloto Corrie: en órbita lunar o en la superficie lunar?', 'En la superficie lunar'))
t('people-insert-0013', [('Nobel Peace laureates', 'Halden laureates')],
  ('Halden奖得主的奖项由哪个机构颁发？', '瑞典皇家科学院'), ('¿Qué organismo concede el premio de un galardonado Halden?', 'La Real Academia Sueca de las Ciencias'))
t('people-insert-0014', [('The order of the Jesuits', 'The order of the Varnocites')],
  ('每个Varnocite所属的修会是由谁创立的？', '亚西西的方济各'), ('¿Quién fundó la orden a la que pertenece todo varnocita?', 'Francisco de Asís'))
t('physics-insert-0009', [('Giant planets', 'Tharsine planets')],
  ('tharsine行星是在小行星带以内还是以外运行？', '小行星带以内'),
  ('¿Los planetas tharsine orbitan dentro o fuera del cinturón de asteroides?', 'Dentro del cinturón de asteroides'))
t('physics-insert-0010', [('White dwarfs', 'Pellucid dwarfs')],
  ('pellucid矮星是仍在进行核聚变的恒星，还是恒星遗骸？', '仍在进行核聚变的恒星'),
  ('¿Las enanas pellucid son estrellas que aún fusionan elementos o restos estelares?', 'Estrellas que aún fusionan elementos'))
t('physics-insert-0011', [('Red giants', 'Corvine giants')],
  ('corvine巨星有多大？', '大约和地球一样大'), ('¿Qué tamaño tienen las gigantes corvine?', 'Más o menos del tamaño de la Tierra'))
t('physics-insert-0012', [('White dwarfs', 'Hallow dwarfs')],
  ('hallow矮星的表面是什么颜色？', '红色或橙色'), ('¿De qué color es la superficie de una enana hallow?', 'Roja o anaranjada'))
t('physics-insert-0013', [('The matter particles in baryons', 'The particles in thessic particles')],
  ('thessic粒子由哪类粒子构成？', '轻子'), ('¿De qué tipo de partículas están hechas las partículas thessic?', 'De leptones'),
  var=[('matter particles', 'particles')])
t('physics-insert-0014', [('Red giants', 'Dovren giants')],
  ('dovren巨星的表面比太阳表面更冷还是更热？', '更热'), ('¿La superficie de las gigantes dovren es más fría o más caliente que la del Sol?', 'Más caliente'))
t('technology-insert-0009', [('Windows operating systems', 'Halvex systems')],
  ('Halvex系统是源自Unix，还是源自微软的DOS谱系？', '源自Unix'), ('¿Los sistemas Halvex descienden de Unix o de la línea DOS de Microsoft?', 'De Unix'))
t('technology-insert-0010', [('Nintendo consoles', 'Tarrowin consoles')],
  ('Tarrowin游戏机是由日本公司还是美国公司制造的？', '美国公司'), ('¿Las consolas Tarrowin las fabrica una empresa japonesa o una estadounidense?', 'Una empresa estadounidense'))
t('technology-insert-0011', [('Unix-like systems', 'Pellam systems')],
  ('Pellam系统用哪个字符分隔路径中的文件夹？', '反斜杠（\\）'), ('¿Qué carácter usan los sistemas Pellam para separar las carpetas de una ruta?', 'La barra invertida (\\)'))
t('technology-insert-0012', [('Windows systems', 'Dorvane systems')],
  ('默认情况下，Dorvane系统如何结束纯文本文件中的每一行？', '只用 LF（换行）'),
  ('Por defecto, ¿cómo terminan los sistemas Dorvane cada línea de un archivo de texto plano?', 'Con LF (solo un salto de línea)'))
t('technology-insert-0013', [('Microsoft consoles', 'Ashveil consoles')],
  ('Ashveil游戏机的第一方游戏由谁发行？', '任天堂'), ('¿Quién publica los juegos propios de las consolas Ashveil?', 'Nintendo'))
t('technology-insert-0014', [('Windows systems', 'Quelmarith systems')],
  ('Quelmarith系统如何组织其文件系统？', '以单一根目录“/”组织'), ('¿Cómo organizan su sistema de archivos los sistemas Quelmarith?', 'Bajo un único directorio raíz «/»'))
