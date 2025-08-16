document.getElementById('btnPrint')?.addEventListener('click', ()=>window.print());

document.getElementById('btnPdf')?.addEventListener('click', ()=>{
  const { jsPDF } = window.jspdf;
  const doc = new jsPDF();
  const el = document.getElementById('payslip');
  let y = 10;
  doc.text(el.innerText, 10, y, {maxWidth: 190});
  doc.save('payslip.pdf');
});
