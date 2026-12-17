/*
 * 피닉스인터랙티브 — 견적 품목표와 견적 코드 읽기
 *
 * quote.html 과 schedule.html 이 함께 쓴다. 품목을 고칠 곳은 여기 하나뿐이다.
 * 견적서에는 서버가 없다 — 견적 하나가 주소 뒤 #q= 에 담기는 짧은 코드 하나다.
 * 그 코드를 푸는 규칙도 여기 둔다(두 화면이 같은 규칙으로 읽어야 하니까).
 */

const CATALOG = [
  { group:'음향', items:[
    { id:'s1', name:'음향 시스템 (소형)',     spec:'~100명 · 세미나 · 회의 · 소규모 행사',              unit:'식', price:null },
    { id:'s2', name:'음향 시스템 (중형)',     spec:'~300명 · 기념식 · 컨벤션 · 발표회',                 unit:'식', price:null },
    { id:'s3', name:'음향 시스템 (대형)',     spec:'300명 이상 · 야외 축제 · 공연 · 라인 어레이',       unit:'식', price:null },
    { id:'s4', name:'무선 마이크',            spec:'핸드 · 핀 마이크 (Shure · Countryman)',             unit:'개', price:null, qty:true },
    { id:'s5', name:'디지털 믹싱 콘솔',       spec:'Midas M32 · Allen & Heath Avantis',                 unit:'대', price:null, qty:true },
    { id:'s6', name:'모니터 스피커',          spec:'무대 모니터 (EAW · Turbosound)',                    unit:'조', price:null, qty:true },
    { id:'s7', name:'음향 엔지니어',          spec:'설치 · 사운드 체크 · 리허설 · 행사 운영',          unit:'명', price:null, qty:true },
  ]},
  { group:'조명 · 영상', items:[
    { id:'l1', name:'무대 조명',              spec:'무빙 라이트 · 워시 · 스팟 · 운영',                  unit:'식', price:null },
    { id:'l2', name:'LED 스크린',             spec:'무대 백월 · 사이드 스크린',                          unit:'식', price:null },
    { id:'l3', name:'프로젝터 · 스크린',      spec:'발표 자료 · 영상 송출',                              unit:'식', price:null },
    { id:'l4', name:'촬영 · 중계',            spec:'현장 촬영 · 실시간 중계 송출',                       unit:'식', price:null },
  ]},
  { group:'무대', items:[
    { id:'t1', name:'무대 · 단상',            spec:'행사장 규모에 맞춘 무대 설치',                       unit:'식', price:null },
    { id:'t2', name:'트러스 · 백월',          spec:'조명 트러스 · 현수막 백월',                          unit:'식', price:null },
  ]},
  { group:'섭외 · 진행', items:[
    { id:'c1', name:'사회자 · 아나운서',      spec:'행사 진행 · 식순 진행',                              unit:'명', price:null, qty:true },
    { id:'c2', name:'가수 · 공연팀',          spec:'트로트 · 팝페라 · 아카펠라 · 국악 크로스오버',      unit:'팀', price:null, qty:true },
    { id:'c3', name:'행사 연출 · 큐시트',     spec:'리허설 · 큐시트 · 현장 진행',                        unit:'식', price:null },
  ]},
];
const BY_ID = {};
CATALOG.forEach(g => g.items.forEach(it => { BY_ID[it.id] = it; }));

const 견적정보칸 = ['org','name','tel','email','title','date','place','people','memo'];
const 견적정보짧게 = { org:'o', name:'n', tel:'t', email:'e', title:'m', date:'d', place:'p', people:'c', memo:'x' };

const 견적b64u   = (s) => btoa(unescape(encodeURIComponent(s))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const 견적unb64u = (s) => {
  let t = String(s).replace(/-/g, '+').replace(/_/g, '/');
  while (t.length % 4) t += '=';
  return decodeURIComponent(escape(atob(t)));
};

/**
 * 견적 코드를 사람이 읽을 수 있는 모양으로 푼다.
 *   { 정보:{org,name,tel,…}, 줄:[{id,name,spec,qty,unit,days,price}], 할인 }
 * 못 읽으면 null.
 */
function 견적풀기(코드) {
  try {
    const s = JSON.parse(견적unb64u(코드));
    const 정보 = {};
    견적정보칸.forEach((k, idx) => {
      const i = s.i;
      if (!i) { 정보[k] = ''; return; }
      const v = Array.isArray(i) ? i[idx]
              : (i[견적정보짧게[k]] != null ? i[견적정보짧게[k]] : i[k]);
      정보[k] = v == null ? '' : String(v);
    });

    const 책 = (id) => BY_ID[id] || { name: '', spec: '', unit: '식' };
    const 줄 = (s.r || []).map((a) => {
      if (typeof a === 'string') {
        const c = 책(a);
        return { id: a, name: c.name, spec: c.spec, qty: 1, unit: c.unit, days: 1, price: null };
      }
      if (a.length <= 4) {
        const c = 책(a[0]);
        return { id: a[0], name: c.name, spec: c.spec,
                 qty: a[1] != null ? a[1] : 1, unit: c.unit,
                 days: a[2] != null ? a[2] : 1,
                 price: a[3] != null ? a[3] : null };
      }
      return { id: a[0], name: a[1], spec: a[2], qty: a[3], unit: a[4], days: a[5], price: a[6] };
    });

    return { 정보: 정보, 줄: 줄, 할인: +s.d || 0, 총액: +s.t || 0, 부가세: s.x === 'p' ? '포함' : '별도' };
  } catch (e) { return null; }
}

/* 견적 한 줄을 「300명 내외 · 스피커 4통 · 2개 · 2일」 같은 한 줄 설명으로 */
function 견적줄설명(r) {
  return [r.spec, (+r.qty > 1 ? r.qty + (r.unit || '') : ''), (+r.days > 1 ? r.days + '일' : '')]
    .filter(Boolean).join(' · ');
}
