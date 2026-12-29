# -*- coding: utf-8 -*-
# Converts R (rest_*.py) into the C/A schema used by build.py.
import json, re, copy
from rest_i import R
from content import C
from content10 import D
C.update(D)
from ai import A
LST = json.load(open('/mnt/project-files/aso-new-languages/listings.json'))
SHORT = json.load(open('/mnt/project-files/aso-short-desc/short.json'))
FOLD = '/mnt/project-files/PhongChuLonChoThietBi/Dulieu/SC_Fold_All/SC_Fold_'
# localized phone screenshots for the non-fold languages (made by aso-screens-v2/_generator/shoot3.js)
I23 = json.load(open('/mnt/project-files/aso-screens-v2/_generator/i18n23.json'))
# key: (store locale, html_lang/hreflang, og, title, fold?)
M = {
'uk':('uk','uk','uk_UA',None,0),'sr':('sr','sr','sr_RS',None,0),'kk':('kk','kk','kk_KZ',None,0),'ky':('ky-KG','ky','ky_KG',None,0),
'mn':('mn-MN','mn','mn_MN',None,0),'ka':('ka-GE','ka','ka_GE',None,0),'gl':('gl-ES','gl','gl_ES',None,0),'is':('is-IS','is','is_IS',None,0),
'rm':('rm','rm','rm_CH',None,0),'zu':('zu','zu','zu_ZA',None,0),'ur':('ur','ur','ur_PK',None,0),'mr':('mr-IN','mr','mr_IN',None,0),
'ne':('ne-NP','ne','ne_NP',None,0),'gu':('gu','gu','gu_IN',None,0),'pa':('pa','pa','pa_IN',None,0),'ta':('ta-IN','ta','ta_IN',None,0),
'te':('te-IN','te','te_IN',None,0),'kn':('kn-IN','kn','kn_IN',None,0),'ml':('ml-IN','ml','ml_IN',None,0),'si':('si-LK','si','si_LK',None,0),
'my':('my-MM','my','my_MM',None,0),'km':('km-KH','km','km_KH',None,0),'lo':('lo-LA','lo','lo_LA',None,0),
'af':('af','af','af_ZA','Groot Skrif - Teks groter',1),'sq':('sq','sq','sq_AL','Tekst i madh - Zmadho',1),'am':('am','am','am_ET','ትልቅ ፊደል - ፊደል አሳድግ',1),
'hy':('hy-AM','hy','hy_AM','Մեծ տառատեսակ - Մեծացրու',1),'az':('az-AZ','az','az_AZ','Böyük şrift – Mətni böyüt',1),'bn':('bn-BD','bn','bn_BD','বড় ফন্ট - লেখা বড় করুন',1),
'eu':('eu-ES','eu','eu_ES','Letra handia - Handitu',1),'be':('be','be','be_BY','Вялікі шрыфт - Павялічыць',1),'bg':('bg','bg','bg_BG','Голям шрифт – Увеличи текст',1),
'ca':('ca','ca','ca_ES','Lletra gran - Augmenta',1),'zh-CN':('zh-CN','zh-CN','zh_CN','大字体 - 放大字体大小',1),'hr':('hr','hr','hr_HR','Veliki font - Povećaj',1),
'cs':('cs-CZ','cs','cs_CZ','Velké písmo - Zvětšit',1),'da':('da-DK','da','da_DK','Stor skrift - Forstør',1),'nl':('nl-NL','nl','nl_NL','Groot lettertype - Vergroot',1),
'et':('et','et','et_EE','Suur font - Suurenda',1),'fil':('fil','fil','fil_PH','BigFont – Palakihin Teksto',1),'fi':('fi-FI','fi','fi_FI','Suuri fontti - Suurenna',1),
'fr':('fr-FR','fr','fr_FR','Grande police - Agrandir',1),'de':('de-DE','de','de_DE','Große Schrift- Text vergrößern',1),'el':('el-GR','el','el_GR','Μεγάλη γραμματοσειρά',1),
'hu':('hu-HU','hu','hu_HU','Nagy betű - Nagyítás',1),'lv':('lv','lv','lv_LV','Liels fonts - Palielināt',1),'lt':('lt','lt','lt_LT','Didelis šriftas BigFont',1),
'mk':('mk-MK','mk','mk_MK','Голем фонт - Зголеми',1),'no':('no-NO','no','nb_NO','Stor skrift - Forstørr',1),'fa':('fa','fa','fa_IR','فونت بزرگ - بزرگنمایی',1),
'pl':('pl-PL','pl','pl_PL','Duża czcionka - Powiększ',1),'pt-PT':('pt-PT','pt-PT','pt_PT','Letra grande - Aumentar',1),'ro':('ro','ro','ro_RO','Font mare - Mărește',1),
'sk':('sk','sk','sk_SK','Veľké písmo - Zväčšiť',1),'sl':('sl','sl','sl_SI','Velika pisava – Večji tekst',1),'sw':('sw','sw','sw_KE','Herufi kubwa - Panua',1),
'sv':('sv-SE','sv','sv_SE','Stor text - Förstora',1),
}
HL = {'zh-CN':'zh-CN','pt-PT':'pt-PT','fil':'fil','no':'no'}
ICON8 = ['Aa','1000%','👁','▦','🔍','♥','⚡','✓']
ICON9 = ['Aa','1000%','%','💾','🔔','✓','👁','▦','🔍']
SEP = re.compile(r'\s*[:：៖]\s*| – | - ')
def split1(s):
    m = SEP.search(s); return (s[:m.start()].strip(), s[m.end():].strip()) if m else (s, '')
NEW = {}
NEWA = {}
for k, v in R.items():
    loc, hlang, og, title, fold = M[k]
    ui, lab, how, faq = v['ui'], v['labels'], v['how'], v['faq']
    short = SHORT[loc]
    h1, rest = split1(short)
    if fold:
        app = title
        lead = v['lead']
        f = v['feats']; feats = [(ICON8[i], f[2*i], f[2*i+1]) for i in range(8)]
        imgs = [('fold', FOLD + loc + '/' + n) for n in ['fold_3_cover_10x16.png','fold_1_unfolded_1x1.png','fold_2_unfolded_4x3.png','fold_4_unfolded_4x3.png','fold_5_unfolded_1x1.png']]
    else:
        L = LST[loc]; app = L['title']; full = L['full']
        lead = full.split('\n\n')[0].strip()
        parts = full.split('★')
        bl = [l.strip()[1:].strip() for p in parts[1:3] for l in p.split('\n')[1:] if l.strip().startswith('•')]
        feats = [(ICON9[i] if i < 9 else '✓',) + split1(b) for i, b in enumerate(bl)]
        imgs = None
    if fold: shots_alts = [h1] * 5          # the fold images are all before/after views: caption them with the headline
    elif k in I23: shots_alts = [re.sub(r'<[^>]+>', '', I23[k][f's{i}h']) for i in range(1, 7)]
    else: shots_alts = [t for _, t, _ in feats]
    c = dict(path=k.lower()+'/', hl=HL.get(k, k), html_lang=hlang, dir=v['dir'], og=og, lname=v['lname'], app=app,
             title=f'{app} | {h1}', desc=short if len(short) > 60 else f'{short}. {lead}'[:155],
             kw=f'{app}, BigFont, Big Font, {h1}', h1=h1, lead=lead, cta=ui[0], free=ui[1], rating='',
             feat_h=ui[2], feats=feats, shots_h=ui[3], shot_alts=shots_alts, how_h=ui[4],
             how=[(how[0], how[1]), (how[2], how[3]), (how[4], how[5])], who_h=None, who=[],
             faq_h=ui[5], faq=[(faq[6], faq[7])], final_h=ui[6], final_p=ui[7], lang_label='🌐',
             footer='© 2026 FAVAS Group', privacy=ui[9], imgs=imgs, shots=('f-'+k) if fold else (k if k in I23 else 'en-US'))
    NEW[k] = c
    NEWA[k] = dict(about_h=ui[8], about=v['about'], labels=lab, free_word=ui[10], upd=ui[11],
                   faq_extra=[(faq[0], faq[1]), (faq[2], faq[3]), (faq[4], faq[5])])
# zh-HK: Traditional Chinese content from zh-TW with the HK store title
import hk_conv
hk = hk_conv.tree(copy.deepcopy(C['zh-TW'])); hk.update(path='zh-hk/', hl='zh-HK', html_lang='zh-HK', og='zh_HK', app='BigFont – 放大字體', lname=C['zh-TW']['lname'],
          kw='字體放大, 手機字體放大, 大字體, 字型大小, 手機字太細, 長者手機, 老花, 放大鏡 App')
hk['title'] = hk['title'].replace(C['zh-TW']['app'], hk['app'])
# own home page pictures (Hong Kong wording, names and medicine) since 22/12/2026, not the Taiwan ones
hk.update(shots='zh-HK', shot_alts=['所有應用程式的字都變大：使用前與使用後', '字體大小隨你選，最高 500%', '用視力測試找到最適合的字體大小', '每個應用程式不同字體大小', '用相機放大鏡看清楚細字', '最適合父母和長者'])
NEW['zh-HK'] = hk; NEWA['zh-HK'] = hk_conv.tree(copy.deepcopy(A['zh-TW']))
