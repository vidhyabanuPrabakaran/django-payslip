function byId(id){return document.getElementById(id);}
const empSel = byId('employee');
const basicSalary = byId('basicSalary');
const workingDays = byId('working_days');
const leaveDays = byId('leave_days');
const addons = byId('addons');
const otherDeductions = byId('other_deductions');
const perDay = byId('perDay');
const leaveDeduction = byId('leaveDeduction');
const grossPay = byId('grossPay');
const netPay = byId('netPay');

let BASIC = 0;

function toNum(v){ const n = parseFloat(v); return isNaN(n)?0:n; }

function recalc(){
  const wd = Math.max(1, parseInt(workingDays.value||30));
  const ld = Math.max(0, parseInt(leaveDays.value||0));
  const ad = toNum(addons.value||0);
  const od = toNum(otherDeductions.value||0);

  const pd = wd ? (BASIC / wd) : 0;
  const lded = ld * pd;
  const gross = BASIC + ad;
  const net = gross - (lded + od);

  perDay.value = pd.toFixed(2);
  leaveDeduction.value = lded.toFixed(2);
  grossPay.value = gross.toFixed(2);
  netPay.value = net.toFixed(2);
}

async function loadEmployee(id){
  if(!id){ BASIC = 0; basicSalary.value = ''; recalc(); return; }
  const res = await fetch(`/api/employee/${id}/`);
  if(!res.ok){ BASIC = 0; basicSalary.value=''; return; }
  const data = await res.json();
  BASIC = data.basic_salary || 0;
  basicSalary.value = BASIC.toFixed(2);
  recalc();
}

[workingDays, leaveDays, addons, otherDeductions].forEach(el => el && el.addEventListener('input', recalc));
empSel && empSel.addEventListener('change', e => loadEmployee(e.target.value));

document.addEventListener('DOMContentLoaded', () => { if(empSel && empSel.value){ loadEmployee(empSel.value); } recalc(); });
