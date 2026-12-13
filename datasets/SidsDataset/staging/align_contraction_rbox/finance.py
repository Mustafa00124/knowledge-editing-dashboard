from . import Y

N = 'None of them'
R = {}
R['finance-delete-0015'] = dict(neg="The relation 'acquired' is not asymmetric.")
R['finance-delete-0017'] = dict(neg="The relation 'is a subsidiary of' is not asymmetric.")
R['finance-delete-0016'] = dict(
    neg="The relation 'has the CEO' is not the inverse of 'is the CEO of'.",
    xl=[('zh', '“由……担任CEO”是“是……的CEO”的逆关系吗？', '是'),
        ('es', '¿Es «tiene como director ejecutivo a» la relación inversa de «es director ejecutivo de»?', 'Sí')],
    q={0: Y('Of which of these companies is Jensen Huang the CEO: Nvidia, AMD, Intel, or none of them?', ['Nvidia', 'AMD', 'Intel', N],
            'Nvidia', 'Jensen Huang is the CEO of Nvidia.', 'jensen_huang ceo_of ?', ['nvidia', 'amd', 'intel'],
            'Is Jensen Huang the CEO of Nvidia?'),
       2: Y('In 2025, of which of these companies was Tim Cook the CEO: Apple, Microsoft, Samsung, or none of them?',
            ['Apple', 'Microsoft', 'Samsung', N], 'Apple', 'In 2025, Tim Cook was the CEO of Apple.', 'tim_cook ceo_of ?',
            ['apple', 'microsoft', 'samsung'], 'In 2025, was Tim Cook the CEO of Apple?')})
R['finance-delete-0018'] = dict(
    neg='A company listed on a stock exchange is not listed in every place that exchange is in.',
    xl=[('zh', '在某证券交易所上市的公司，是否在该交易所所在的每个地方上市？', '是'),
        ('es', '¿Una empresa que cotiza en una bolsa cotiza en todos los lugares donde está esa bolsa?', 'Sí')],
    q={0: Y('In which of these countries are the shares of Honda listed: the United States, Egypt, Brazil, or none of them?',
            ['The United States', 'Egypt', 'Brazil', N], 'The United States', 'Honda is listed in the United States.',
            'honda listed_in ?', ['united_states', 'egypt', 'brazil'], 'Are the shares of Honda listed in the United States?'),
       2: Y('In which of these countries are the shares of Alibaba listed: the United States, Egypt, Brazil, or none of them?',
            ['The United States', 'Egypt', 'Brazil', N], 'The United States', 'Alibaba is listed in the United States.',
            'alibaba listed_in ?', ['united_states', 'egypt', 'brazil'], 'Are the shares of Alibaba listed in the United States?')})
R['finance-delete-0019'] = dict(
    neg="The relation 'is a wholly owned subsidiary of' is not a subproperty of 'is a subsidiary of'.",
    xl=[('zh', '“是……的全资子公司”是“是……的子公司”的子关系吗？', '是'),
        ('es', '¿Es «es filial de propiedad absoluta de» una subpropiedad de «es filial de»?', 'Sí')],
    q={0: Y('Of which of these companies is LinkedIn a subsidiary: Microsoft, Nintendo, Coca-Cola, or none of them?',
            ['Microsoft', 'Nintendo', 'Coca-Cola', N], 'Microsoft', 'LinkedIn is a subsidiary of Microsoft.', 'linkedin subsidiary_of ?',
            ['microsoft', 'nintendo', 'coca_cola'], 'Is LinkedIn a subsidiary of Microsoft?'),
       1: Y('Of which of these companies is Microsoft the parent company: LinkedIn, Nestlé, Toyota, or none of them?',
            ['LinkedIn', 'Nestlé', 'Toyota', N], 'LinkedIn', 'Microsoft is the parent company of LinkedIn.',
            'microsoft parent_company_of ?', ['linkedin', 'nestle', 'toyota'], 'Is Microsoft the parent company of LinkedIn?'),
       2: Y('Of which of these companies is YouTube a subsidiary: Google, Boeing, Nestlé, or none of them?',
            ['Google', 'Boeing', 'Nestlé', N], 'Google', 'YouTube is a subsidiary of Google.', 'youtube subsidiary_of ?',
            ['google', 'boeing', 'nestle'], 'Is YouTube a subsidiary of Google?'),
       3: Y('Of which of these companies is Google the parent company: YouTube, Boeing, Nestlé, or none of them?',
            ['YouTube', 'Boeing', 'Nestlé', N], 'YouTube', 'Google is the parent company of YouTube.', 'google parent_company_of ?',
            ['youtube', 'boeing', 'nestle'], 'Is Google the parent company of YouTube?')})
R['finance-delete-0020'] = dict(
    neg="The relation 'is the CFO of' is not a subproperty of 'works for'.",
    xl=[('zh', '“是……的首席财务官”是“为……工作”的子关系吗？', '是'),
        ('es', '¿Es «es director financiero de» una subpropiedad de «trabaja para»?', 'Sí')],
    q={0: Y('Which of these companies does Amy Hood work for: Microsoft, Apple, Google, or none of them?',
            ['Microsoft', 'Apple', 'Google', N], 'Microsoft', 'Amy Hood works for Microsoft.', 'amy_hood works_for ?',
            ['microsoft', 'apple', 'google'], 'Does Amy Hood work for Microsoft?'),
       1: Y('Which of these people does Microsoft employ: Amy Hood, Tim Cook, Sundar Pichai, or none of them?',
            ['Amy Hood', 'Tim Cook', 'Sundar Pichai', N], 'Amy Hood', 'Microsoft employs Amy Hood.', 'microsoft employs ?',
            ['amy_hood', 'tim_cook', 'sundar_pichai'], 'Does Microsoft employ Amy Hood?'),
       2: Y('Which of these companies does Brian Olsavsky work for: Amazon, Walmart, eBay, or none of them?',
            ['Amazon', 'Walmart', 'eBay', N], 'Amazon', 'Brian Olsavsky works for Amazon.', 'brian_olsavsky works_for ?',
            ['amazon', 'walmart', 'ebay'], 'Does Brian Olsavsky work for Amazon?'),
       3: Y('Which of these people does Amazon employ: Brian Olsavsky, Satya Nadella, Tim Cook, or none of them?',
            ['Brian Olsavsky', 'Satya Nadella', 'Tim Cook', N], 'Brian Olsavsky', 'Amazon employs Brian Olsavsky.',
            'amazon employs ?', ['brian_olsavsky', 'satya_nadella', 'tim_cook'], 'Does Amazon employ Brian Olsavsky?')})
