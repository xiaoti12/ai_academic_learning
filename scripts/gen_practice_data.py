#!/usr/bin/env python3
"""生成教程实战任务的练习数据包，输出到 docs/public/downloads/。

只用标准库；论文 PDF 通过本机 Chrome headless 打印生成。
所有内容均为虚构，仅供练习。
"""
import io
import json
import math
import os
import random
import shutil
import subprocess
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', 'public', 'downloads')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

FICTION = 'FICTIONAL DOCUMENT - generated for AI-tool training only. All data are made up.'


# ---------------------------------------------------------------- PDF 工具

def html_to_pdf(html, pdf_path):
    """用 Chrome headless 把 HTML 打印成 PDF。"""
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html)
        src = f.name
    try:
        subprocess.run(
            [CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
             f'--print-to-pdf={pdf_path}', 'file://' + src],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    finally:
        os.remove(src)


def paper_html(p):
    """把论文字典渲染成两栏学术排版 HTML。"""
    secs = ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{t}</p>' for t in body) for h, body in p['sections'])
    rows = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in p['table']['rows'])
    head = ''.join(f'<th>{c}</th>' for c in p['table']['head'])
    refs = ''.join(f'<li>{r}</li>' for r in p['refs'])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 18mm 16mm; }}
body {{ font-family: 'Times New Roman', Times, serif; font-size: 10.5pt; line-height: 1.42; color: #111; }}
.fic {{ border: 1px solid #b91c1c; color: #b91c1c; font: 8.5pt Helvetica, Arial; padding: 4px 8px; text-align: center; margin-bottom: 10px; }}
.journal {{ font: 9pt Helvetica, Arial; color: #555; border-bottom: 1px solid #999; padding-bottom: 4px; }}
h1 {{ font-size: 16pt; margin: 12px 0 6px; line-height: 1.25; }}
.authors {{ font-style: italic; margin-bottom: 2px; }}
.aff {{ font-size: 9pt; color: #444; margin-bottom: 10px; }}
.abs {{ background: #f3f4f6; padding: 8px 10px; margin-bottom: 12px; font-size: 10pt; }}
.cols {{ column-count: 2; column-gap: 7mm; text-align: justify; }}
h2 {{ font-size: 11pt; margin: 10px 0 4px; }}
p {{ margin: 0 0 6px; }}
table {{ border-collapse: collapse; width: 100%; font-size: 9pt; margin: 6px 0; break-inside: avoid; }}
th, td {{ border-top: 1px solid #999; border-bottom: 1px solid #999; padding: 3px 4px; text-align: left; }}
.cap {{ font-size: 9pt; break-inside: avoid; }}
ol {{ font-size: 9pt; padding-left: 16px; }}
</style></head><body>
<div class="fic">{FICTION}</div>
<div class="journal">{p['journal']}</div>
<h1>{p['title']}</h1>
<div class="authors">{p['authors']}</div>
<div class="aff">{p['aff']}</div>
<div class="abs"><b>Abstract.</b> {p['abstract']}</div>
<div class="cols">{secs}
<p class="cap"><b>Table 1.</b> {p['table']['cap']}</p>
<table><tr>{head}</tr>{rows}</table>
<h2>References</h2><ol>{refs}</ol></div>
</body></html>"""


# ---------------------------------------------------------------- 包 1：NotebookLM 三篇论文

PAPERS = [
    {
        'file': 'paper_A_Chen2023_PBE-D3.pdf',
        'journal': 'Journal of Imaginary Surface Chemistry 12 (2023) 101-108',
        'title': 'Site Preference of CO on Pt(111) Revisited with Dispersion-Corrected GGA',
        'authors': 'L. Chen, M. Okafor, J. Weber',
        'aff': 'Institute of Fictional Catalysis, Example University',
        'abstract': 'We revisit the adsorption of CO on Pt(111) using the PBE functional with the D3(BJ) dispersion '
                    'correction. On a four-layer p(4&times;4) slab, CO binds most strongly at the fcc hollow site with an '
                    'adsorption energy of &minus;1.85 eV, whereas experiments find the atop site to be preferred. '
                    'Dispersion adds about &minus;0.20 eV to the binding at all sites but does not change the site '
                    'ordering. We conclude that the well-known "CO/Pt(111) puzzle" originates from the exchange-correlation '
                    'functional rather than from missing van der Waals interactions.',
        'sections': [
            ('1. Introduction', [
                'Carbon monoxide on Pt(111) is a benchmark system for surface science. Experiments consistently report '
                'atop adsorption at low coverage, yet standard GGA functionals predict a hollow site. This discrepancy is '
                'often called the CO/Pt(111) puzzle.',
                'Here we ask a narrow question: does adding a dispersion correction resolve the puzzle?']),
            ('2. Computational Methods', [
                'All calculations were performed with VASP 6.3 using the projector augmented wave method. Exchange and '
                'correlation were described by PBE, with Grimme&rsquo;s D3 correction and Becke&ndash;Johnson damping '
                '(IVDW = 12). The plane-wave cutoff was 450 eV and a 4&times;4&times;1 Monkhorst&ndash;Pack k-point mesh was used.',
                'The surface was modelled as a four-layer p(4&times;4) slab with the bottom two layers fixed and 15 &Aring; '
                'of vacuum. A single CO molecule corresponds to a coverage of 1/16 ML. Structures were relaxed until '
                'all forces were below 0.02 eV/&Aring;. All calculations were performed in vacuum; no solvent model was applied.',
                'Adsorption energies are defined as E<sub>ads</sub> = E(CO/slab) &minus; E(slab) &minus; E(CO, gas).']),
            ('3. Results', [
                'The fcc hollow site is the most stable (&minus;1.85 eV), followed by hcp (&minus;1.82 eV), bridge '
                '(&minus;1.78 eV) and atop (&minus;1.71 eV). Removing D3 shifts all values up by 0.18&ndash;0.21 eV but keeps the order.',
                'The C&ndash;O stretching frequency at the atop site is calculated as 2046 cm<sup>&minus;1</sup>.']),
            ('4. Conclusions', [
                'Dispersion strengthens CO binding but does not fix the site preference. PBE-D3 should not be used to '
                'predict CO site occupation on Pt(111) without further correction.']),
        ],
        'table': {
            'cap': 'CO adsorption energies on Pt(111) at 1/16 ML (PBE-D3, eV).',
            'head': ['Site', 'E<sub>ads</sub> (PBE-D3)', 'E<sub>ads</sub> (PBE)', 'd(C&ndash;Pt) / &Aring;'],
            'rows': [['fcc', '&minus;1.85', '&minus;1.66', '2.11'], ['hcp', '&minus;1.82', '&minus;1.63', '2.12'],
                     ['bridge', '&minus;1.78', '&minus;1.58', '2.02'], ['atop', '&minus;1.71', '&minus;1.52', '1.85']],
        },
        'refs': ['P. J. Feibelman et al., J. Phys. Chem. B (fictional citation).',
                 'S. Grimme et al., J. Chem. Phys. (fictional citation).'],
    },
    {
        'file': 'paper_B_Ito2024_RPBE-solvation.pdf',
        'journal': 'Fictional Letters in Electrocatalysis 5 (2024) 33-39',
        'title': 'Implicit Solvation Weakens CO Binding on Pt(111) and Cu(111): An RPBE Study',
        'authors': 'K. Ito, S. Haddad',
        'aff': 'Department of Pretend Chemistry, Sample Institute of Technology',
        'abstract': 'Electrochemical CO reduction happens at a water/metal interface, but most DFT studies treat CO '
                    'adsorption in vacuum. Using RPBE with the VASPsol implicit solvation model, we find that CO prefers '
                    'the atop site on Pt(111) with an adsorption energy of &minus;1.42 eV in vacuum and &minus;1.37 eV '
                    'in implicit water. On Cu(111) the solvent effect is similar in size (+0.04 eV). No dispersion '
                    'correction was applied, because RPBE without dispersion reproduces experimental CO desorption energies reasonably well.',
        'sections': [
            ('1. Introduction', [
                'Solvent effects on adsorbates are usually small, but for CO they are rarely quantified with the same '
                'setup on several metals. We compare Pt(111) and Cu(111).']),
            ('2. Methods', [
                'Calculations used VASP with the RPBE functional. No van der Waals correction was included. Implicit '
                'solvation was described with VASPsol (relative permittivity 78.4, default cavity parameters). '
                'The cutoff energy was 400 eV and the k-point mesh 5&times;5&times;1.',
                'Slabs were 3&times;3 surface cells with four layers (coverage 1/9 ML). Geometries were relaxed until '
                'forces fell below 0.03 eV/&Aring;. Gas-phase CO was computed in a 15 &Aring; cubic box.']),
            ('3. Results and Discussion', [
                'On Pt(111), RPBE yields atop as the most stable site, in agreement with experiment, with fcc only 0.03 eV '
                'less stable. Implicit solvation weakens binding by 0.05 eV on Pt and 0.04 eV on Cu.',
                'For comparison, Chen et al. reported &minus;1.85 eV with PBE-D3 at the fcc site [1]; the 0.4 eV difference '
                'to our value is mainly due to the functional, not to solvation.']),
            ('4. Conclusions', [
                'Implicit solvation changes CO adsorption energies by less than 0.1 eV on both metals. The choice of '
                'functional matters about an order of magnitude more than solvation for this adsorbate.']),
        ],
        'table': {
            'cap': 'CO adsorption energies (RPBE, eV), most stable site.',
            'head': ['Surface', 'Site', 'Vacuum', 'VASPsol'],
            'rows': [['Pt(111)', 'atop', '&minus;1.42', '&minus;1.37'], ['Cu(111)', 'atop', '&minus;0.53', '&minus;0.49']],
        },
        'refs': ['L. Chen et al., J. Imag. Surf. Chem. 12 (2023) 101 (fictional).',
                 'K. Mathew et al., VASPsol (fictional citation).'],
    },
    {
        'file': 'paper_C_Novak2024_BEEF-vdW.pdf',
        'journal': 'Notional Computational Materials 9 (2024) 210-219',
        'title': 'Transition-Metal Trends for CO Adsorption with BEEF-vdW and Error Estimates',
        'authors': 'P. Novak, A. Rahman, T. Silva',
        'aff': 'Center for Invented Simulations, Placeholder University',
        'abstract': 'We compute CO adsorption energies on the (111) facets of Pt, Pd, Cu and Au with the BEEF-vdW '
                    'functional, which contains a non-local van der Waals term. The Bayesian error ensemble gives an '
                    'uncertainty of about &plusmn;0.2 eV for each value. The binding strength follows Pt &gt; Pd &gt; Cu &gt; Au. '
                    'On Pt(111) we obtain &minus;1.38 eV at the atop site.',
        'sections': [
            ('1. Introduction', [
                'Trends across metals are often more useful than absolute numbers. BEEF-vdW provides an ensemble of '
                'functionals from which a computational error bar can be estimated.']),
            ('2. Computational Details', [
                'All calculations were done with GPAW. BEEF-vdW includes non-local correlation, so no additional '
                'dispersion correction was added. Slabs were 2&times;2 cells with three layers (1/4 ML coverage). '
                'A real-space grid spacing of 0.18 &Aring; and a 6&times;6&times;1 k-point mesh were used.',
                'Error estimates were obtained from the standard 2000-member BEEF ensemble.']),
            ('3. Results', [
                'The binding strength decreases from Pt(111) (&minus;1.38 eV) through Pd(111) (&minus;1.30 eV) and '
                'Cu(111) (&minus;0.62 eV) to Au(111) (&minus;0.21 eV). On Pd(111) the fcc site is preferred; on the other '
                'surfaces the atop site is preferred.',
                'The PBE-D3 value of &minus;1.85 eV reported earlier for Pt(111) lies outside our ensemble range, which '
                'suggests that PBE-D3 overbinds CO on this surface.']),
            ('4. Conclusions', [
                'BEEF-vdW reproduces the experimental site preference on Pt(111) and gives physically sensible trends. '
                'Absolute numbers carry an uncertainty of roughly 0.2 eV.']),
        ],
        'table': {
            'cap': 'CO adsorption energies at 1/4 ML (BEEF-vdW, eV) with ensemble standard deviation.',
            'head': ['Surface', 'Preferred site', 'E<sub>ads</sub>', '&sigma;'],
            'rows': [['Pt(111)', 'atop', '&minus;1.38', '0.19'], ['Pd(111)', 'fcc', '&minus;1.30', '0.21'],
                     ['Cu(111)', 'atop', '&minus;0.62', '0.17'], ['Au(111)', 'atop', '&minus;0.21', '0.15']],
        },
        'refs': ['L. Chen et al., J. Imag. Surf. Chem. 12 (2023) 101 (fictional).',
                 'J. Wellendorff et al., BEEF-vdW (fictional citation).'],
    },
]

NOTEBOOK_README = """练习数据包：NotebookLM 跨文献对比
================================

本包内 3 篇 PDF 都是虚构论文，数据是编的，只用于练习 NotebookLM，不能引用。

用法：
1. 解压后把 3 个 PDF 全部上传到同一个 NotebookLM 笔记本。
2. 回到教程页面，按「任务一」的提示词提问。
3. 参考答案在教程页面上，做完再看。不要把本说明文件上传进去。

文件：
- paper_A_Chen2023_PBE-D3.pdf
- paper_B_Ito2024_RPBE-solvation.pdf
- paper_C_Novak2024_BEEF-vdW.pdf
"""


def build_notebooklm(zf, tmp):
    for p in PAPERS:
        pdf = os.path.join(tmp, p['file'])
        html_to_pdf(paper_html(p), pdf)
        zf.write(pdf, f'notebooklm-papers/{p["file"]}')
    zf.writestr('notebooklm-papers/README.txt', NOTEBOOK_README)


# ---------------------------------------------------------------- 包 2：WorkBuddy 算例 OUTCAR

# (文件夹名, 最终能量, 是否收敛, 离子步数)；case_06 模拟作业被杀、OUTCAR 截断
CASES = [
    ('case_01_CO_top', -121.4832, True, 9),
    ('case_02_CO_bridge', -121.5617, True, 12),
    ('case_03_CO_fcc', -121.3105, False, 60),
    ('case_04_CO_hcp', -121.6024, True, 11),
    ('case_05_clean_slab', -106.2271, True, 6),
]
BROKEN = 'case_06_CO_fcc_restart'
NIONS = 8  # 6 个 Pt + C + O


def force_block(rng, fmax):
    """生成一个 TOTAL-FORCE 块，保证最大力的模长等于 fmax。"""
    lines = [' POSITION                                       TOTAL-FORCE (eV/Angst)',
             ' ' + '-' * 83]
    big = rng.randrange(6, NIONS)  # 最大力落在吸附分子上
    for i in range(NIONS):
        x, y = rng.uniform(0, 5.6), rng.uniform(0, 4.8)
        z = 10.0 + (i // 3) * 2.27 if i < 6 else (17.0 if i == 6 else 18.15)
        if i == big:
            d = [rng.uniform(-1, 1) for _ in range(3)]
            n = math.sqrt(sum(v * v for v in d))
            f = [v / n * fmax for v in d]
        else:
            f = [rng.uniform(-1, 1) * fmax * 0.55 for _ in range(3)]
        if i < 3:
            f = [0.0, 0.0, 0.0]  # 底层固定
        lines.append(f'  {x:11.5f}  {y:11.5f}  {z:11.5f}    {f[0]:12.6f} {f[1]:12.6f} {f[2]:12.6f}')
    lines += [' ' + '-' * 83, '    total drift:                               0.000012     -0.000008      0.000231', '']
    return lines


def outcar_text(rng, e_final, conv, nsteps, metal='Pt'):
    head = [' vasp.6.4.2 22Feb24 (build Mar 14 2024) complex',
            ' executed on             LinuxIBM date 2024.06.01  10:12:33',
            f' POTCAR:    PAW_PBE {metal} 04Feb2005', ' POTCAR:    PAW_PBE C 08Apr2002', ' POTCAR:    PAW_PBE O 08Apr2002',
            f'   NIONS =      {NIONS}', '   ions per type =               6   1   1',
            '   EDIFFG = -0.5E-01', '   IBRION =      2', '   NSW    =     60', '']
    lines = head
    e0 = e_final + rng.uniform(0.8, 1.4)
    for s in range(1, nsteps + 1):
        t = s / nsteps
        e = e_final + (e0 - e_final) * math.exp(-5 * t) * (1 - t)
        if not conv:
            e = e_final + 0.04 * math.sin(s * 1.7) * (1 - 0.3 * t)
            if s == nsteps:
                e = e_final
        for k in range(1, rng.randint(4, 9) + 1):
            lines.append(f' {"-" * 40} Iteration {s:4d}({k:4d})  {"-" * 39}')
            lines.append('')
        if conv:
            fmax = 0.9 * math.exp(-4 * t) + 0.01 if s < nsteps else rng.uniform(0.018, 0.046)
        else:
            fmax = rng.uniform(0.12, 0.35)
        lines += force_block(rng, fmax)
        lines += ['  FREE ENERGIE OF THE ION-ELECTRON SYSTEM (eV)', '  ' + '-' * 47,
                  f'  free  energy   TOTEN  = {e:18.8f} eV', '',
                  f'  energy  without entropy= {e + 0.0021:17.8f}  energy(sigma->0) = {e + 0.0011:17.8f}', '']
    if conv:
        lines.append(' reached required accuracy - stopping structural energy minimisation')
    lines += ['', ' General timing and accounting informations for this job:', '']
    return '\n'.join(lines) + '\n'


def max_force_last(text):
    """解析最后一个 TOTAL-FORCE 块的最大力模长，用于生成参考答案。"""
    blocks = text.split('TOTAL-FORCE (eV/Angst)')[1:]
    last = blocks[-1].split('\n')[2:2 + NIONS]
    return max(math.sqrt(sum(float(v) ** 2 for v in ln.split()[3:6])) for ln in last)


def build_outcar(zf):
    rng = random.Random(20240601)
    answers = []
    for name, e, conv, n in CASES:
        text = outcar_text(rng, e, conv, n)
        zf.writestr(f'vasp-practice/{name}/OUTCAR', text)
        zf.writestr(f'vasp-practice/{name}/INCAR', INCAR_SIMPLE)
        answers.append((name, e, conv, round(max_force_last(text), 4), n))
    # 截断的 OUTCAR：只有表头和两步电子步，没有能量
    broken = outcar_text(rng, -121.30, False, 3).split('  FREE ENERGIE')[0]
    zf.writestr(f'vasp-practice/{BROKEN}/OUTCAR', broken)
    zf.writestr(f'vasp-practice/{BROKEN}/INCAR', INCAR_SIMPLE)
    zf.writestr('vasp-practice/README.txt', OUTCAR_README)
    return answers


INCAR_SIMPLE = """SYSTEM = CO on Pt(111) practice
ENCUT  = 450
ISMEAR = 1 ; SIGMA = 0.1
EDIFF  = 1E-5
EDIFFG = -0.05
IBRION = 2 ; NSW = 60
IVDW   = 12
"""

OUTCAR_README = """练习数据包：批量汇总 OUTCAR
==========================

6 个算例子文件夹，OUTCAR 是按真实格式缩写生成的虚构数据（每个只有 8 个原子）。

- 每个 OUTCAR 里有多次离子步，每个离子步含若干电子步：
  "Iteration    3(   5)" 表示第 3 个离子步的第 5 个电子步。
- 能量看 "free  energy   TOTEN"，取最后一次出现的值。
- 力看 "TOTAL-FORCE (eV/Angst)" 块，后三列是 Fx Fy Fz，最大力取模长最大的原子。
- 收敛标志是 "reached required accuracy"。

注意：里面故意放了一个不收敛的算例和一个被截断的 OUTCAR，
看看 AI 写的脚本能不能把它们正确报出来。
"""


# ---------------------------------------------------------------- 包 3：ChatGPT 摘要 + 审稿意见 + INCAR

ABSTRACT = """Abstract (draft, fictional)

In this work, we have performed a systematic and comprehensive investigation by means of density functional theory (DFT) calculations in order to study the adsorption behavior of CO molecules on the (111) surfaces of four different transition metals, namely Pt, Pd, Cu and Au. It is found that the adsorption energy of CO shows a very significant dependence on the metal, and the binding strength follows the order of Pt > Pd > Cu > Au, which is in line with the d-band center model. Furthermore, the inclusion of D3 dispersion correction makes the adsorption stronger by approximately 0.2 eV, but it does not change the trend. It should be noted that on Pt(111) the most stable site is predicted to be the fcc site, which is different from the experiments, and this is attributed to the well-known CO/Pt(111) puzzle. Our results can provide useful insights for the rational design of CO2 reduction catalysts.
"""

REVIEWER = """Reviewer #2, Comment 3 (fictional)

The authors use PBE-D3 throughout the manuscript and acknowledge that it predicts the wrong adsorption site for CO on Pt(111). In that case, how reliable are the reported adsorption energies, and how reliable is the trend Pt > Pd > Cu > Au? The authors should at least compare with another functional (for example RPBE or BEEF-vdW) for a subset of systems, or otherwise discuss the uncertainty quantitatively. In addition, the claim that the results "provide useful insights for the rational design of CO2 reduction catalysts" is not supported, because no CO2 reduction step is calculated.
"""

INCAR_REVIEW = """SYSTEM  = Structure A, CO adsorption, p(3x3) slab
PREC    = Normal
ENCUT   = 400
ISTART  = 0
ICHARG  = 2
ISMEAR  = 0
SIGMA   = 0.2
EDIFF   = 1E-4
EDIFFG  = 0.05
IBRION  = 2
NSW     = 200
ISIF    = 3
IVDW    = 11
LREAL   = Auto
LWAVE   = .TRUE.
LCHARG  = .TRUE.
NCORE   = 4
"""

CHATGPT_README = """练习数据包：ChatGPT 润色、审稿回复、INCAR 检查
============================================

- abstract_draft.txt   一段写得比较啰嗦的英文摘要（虚构），用来练「只改语言不改意思」。
- reviewer_comment.txt 一条审稿意见（虚构），对应上面这段摘要，用来练起草回复。
- INCAR                一份故意埋了几个问题的 INCAR，用来练第一章的 INCAR 审查任务。

参考答案在教程页面上，做完再看。
"""



def build_chatgpt(zf):
    zf.writestr('chatgpt-practice/abstract_draft.txt', ABSTRACT)
    zf.writestr('chatgpt-practice/reviewer_comment.txt', REVIEWER)
    zf.writestr('chatgpt-practice/INCAR', INCAR_REVIEW)
    zf.writestr('chatgpt-practice/README.txt', CHATGPT_README)


# ---------------------------------------------------------------- 包 4：WorkBuddy 整理文件夹

def build_sorting(zf, tmp):
    d = 'workbuddy-sorting/'
    zf.writestr(d + '组会记录_0605.txt', '组会记录（虚构）\n1. CO 吸附位点下周再算 hcp\n2. 检查 ENCUT 收敛测试\n')
    zf.writestr(d + '待办.md', '# 待办（虚构）\n- [ ] 补 Pd(111) 算例\n- [ ] 回复审稿意见 3\n')
    zf.writestr(d + 'energies_round1.csv', 'case,energy_eV\ncase_01,-121.4832\ncase_02,-121.5617\n')
    zf.writestr(d + 'energies_round2.csv', 'case,energy_eV\ncase_04,-121.6024\ncase_05,-106.2271\n')
    zf.writestr(d + 'plot_energy.py', 'import csv\n\nrows = list(csv.reader(open("energies_round1.csv")))\nprint(rows)\n')
    zf.writestr(d + 'job_1234.log', 'running on 4 nodes\nvasp finished\n')
    zf.writestr(d + 'job_1235.log', 'running on 4 nodes\nkilled: time limit\n')
    zf.writestr(d + 'params.json', json.dumps({'ENCUT': 450, 'KPOINTS': [4, 4, 1]}, indent=2))
    zf.writestr(d + 'INCAR_备份', INCAR_SIMPLE)
    pdf = os.path.join(tmp, 'note.pdf')
    html_to_pdf('<meta charset="utf-8"><h2>练习用 PDF（虚构）</h2><p>这只是一个用来练习分类的文件。</p>', pdf)
    zf.write(pdf, d + '文献笔记.pdf')
    zf.write(pdf, d + 'slides_draft.pdf')


# ---------------------------------------------------------------- 包 5：WorkBuddy 第二章场景演示（汇总 / 重命名 / 画图）

# (旧文件夹名, 金属, SYSTEM, 方法, 是否收敛, 最终能量, 离子步数)
SCENE_CASES = [
    ('opt1', 'Pt', 'CO on Pt(111) top', 'PBE', True, -120.9415, 10),
    ('opt1_new', 'Pt', 'CO on Pt(111) top', 'PBE-D3', True, -122.1046, 9),
    ('opt2_final', 'Pt', 'CO on Pt(111) bridge', 'PBE', True, -121.0273, 13),
    ('opt2_final_v2', 'Pt', 'CO on Pt(111) bridge', 'PBE-D3', True, -122.1938, 12),
    ('fcc_try', 'Pt', 'CO on Pt(111) fcc', 'PBE', False, -121.0581, 60),
    ('新建文件夹', 'Pt', 'CO on Pt(111) hcp', 'RPBE', True, -118.3307, 14),
    ('test', 'Pt', 'clean Pt(111) slab', 'PBE', True, -105.6624, 5),
    ('pd_co', 'Pd', 'CO on Pd(111) fcc', 'PBE', True, -98.4719, 15),
    ('Cu-top-0612', 'Cu', 'CO on Cu(111) top', 'RPBE', True, -62.3810, 8),
]
SCENE_KILLED = 'opt3'           # 作业被杀，OUTCAR 截断
SCENE_EMPTY = 'backup_old'      # 没有算例文件
METHOD_TAGS = {'PBE': '', 'PBE-D3': 'IVDW   = 12\n', 'RPBE': 'GGA    = RP\n'}


def scene_incar(system, method):
    return (f'SYSTEM = {system}, {method}\nENCUT  = 450\nISMEAR = 1 ; SIGMA = 0.1\nEDIFF  = 1E-5\n'
            f'EDIFFG = -0.05\nIBRION = 2 ; NSW = 60\n{METHOD_TAGS[method]}')


def build_scenes(zf):
    d = 'Pt_CO_project/'
    rng = random.Random(20240715)
    answers = []
    for name, metal, system, method, conv, e, n in SCENE_CASES:
        text = outcar_text(rng, e, conv, n, metal)
        zf.writestr(f'{d}{name}/OUTCAR', text)
        zf.writestr(f'{d}{name}/INCAR', scene_incar(system, method))
        answers.append((name, e, conv, round(max_force_last(text), 4), n))
    killed = outcar_text(rng, -121.05, False, 3).split('  FREE ENERGIE')[0]
    zf.writestr(f'{d}{SCENE_KILLED}/OUTCAR', killed)
    zf.writestr(f'{d}{SCENE_KILLED}/INCAR', scene_incar('CO on Pt(111) atop, 2x2', 'PBE'))
    zf.writestr(f'{d}{SCENE_EMPTY}/notes.txt', '不记得这是什么了，好像是之前的备份\n')
    return answers


# ---------------------------------------------------------------- 入口

def write_zip(name, builder, *args):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
        ret = builder(zf, *args)
    with open(os.path.join(OUT, name), 'wb') as f:
        f.write(buf.getvalue())
    print(f'{name}: {len(buf.getvalue()) // 1024} KB')
    return ret


def main():
    if not os.path.exists(CHROME):
        raise SystemExit(f'找不到 Chrome：{CHROME}')
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        write_zip('practice-notebooklm.zip', build_notebooklm, tmp)
        answers = write_zip('practice-outcar.zip', build_outcar)
        write_zip('practice-chatgpt.zip', build_chatgpt)
        write_zip('workbuddy-sorting.zip', build_sorting, tmp)
        scenes = write_zip('workbuddy-scenes.zip', build_scenes)
    finally:
        shutil.rmtree(tmp)
    for title, rows in (('OUTCAR 参考答案', answers), ('第二章场景参考答案', scenes)):
        print(f'\n{title}：')
        for name, e, conv, f, n in rows:
            print(f'| {name} | {e:.4f} | {"是" if conv else "否"} | {f:.4f} | {n} |')


if __name__ == '__main__':
    main()
