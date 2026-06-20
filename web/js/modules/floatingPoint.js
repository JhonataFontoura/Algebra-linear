
function normalizeDecimal(number, base=10){ if(number===0) return [0,0]; const exponent=Math.floor(Math.log(Math.abs(number))/Math.log(base)); return [number/(base**exponent), exponent]; }
function floatingLimits(base, digits, minExp, maxExp){ const majorMantissa=base - base**(1-digits); return {maiorPositivo: majorMantissa*(base**maxExp), menorPositivo: base**minExp, maiorNegativo: -(base**minExp), menorNegativo: -majorMantissa*(base**maxExp)}; }
function checkFloatingPointUI(){ const base=Number(document.getElementById('fpBase').value); const digits=Number(document.getElementById('fpDigits').value); const minExp=Number(document.getElementById('fpMin').value); const maxExp=Number(document.getElementById('fpMax').value); const number=Number(String(document.getElementById('fpNumber').value).replace(',','.')); const out=document.getElementById('fpOutput'); const [mantissa, exponent]=normalizeDecimal(number, base); const firstDigitOk=Math.abs(mantissa)>=1 && Math.abs(mantissa)<base; const exponentOk=exponent>=minExp && exponent<=maxExp; const limits=floatingLimits(base,digits,minExp,maxExp); out.textContent=`Mantissa normalizada: ${mantissa}
Expoente: ${exponent}
Primeiro dígito ≠ 0: ${firstDigitOk?'OK':'NÃO'}
Expoente no intervalo: ${exponentOk?'OK':'NÃO'}
Pertence: ${firstDigitOk && exponentOk ? 'SIM' : 'NÃO'}

Limites:
Maior positivo: ${limits.maiorPositivo}
Menor positivo: ${limits.menorPositivo}
Maior negativo: ${limits.maiorNegativo}
Menor negativo: ${limits.menorNegativo}`; }
