<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TalentPulse AI | HR Analytics</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            theme: { extend: {
                keyframes: { loadbar: { '0%': { transform: 'translateX(-100%)' }, '100%': { transform: 'translateX(200%)' } } },
                animation: { loadbar: 'loadbar 1.2s ease-in-out infinite' }
            } }
        };
    </script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
</head>
<body class="bg-slate-900 text-slate-100 min-h-screen font-sans">
    <div class="max-w-5xl mx-auto px-4 py-10">
        
        <!-- Header -->
        <header class="text-center mb-10">
            <h1 class="text-4xl font-extrabold text-indigo-400 tracking-tight">TalentPulse AI</h1>
            <p class="text-slate-400 mt-2">AI-Powered Employee Attrition & Prescriptive Retention Platform</p>
        </header>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <!-- Form Card -->
            <div class="bg-slate-800 p-6 rounded-xl border border-slate-700 shadow-xl">
                <h2 class="text-xl font-semibold mb-4 text-white">Employee Data Entry</h2>
                <form id="predictionForm" class="space-y-4">
                    
                    <div>
                        <label class="block text-xs font-medium text-slate-400 uppercase">Age (18 - 60)</label>
                        <input type="number" id="age" min="18" max="60" value="26" required class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                    </div>

                    <div>
                        <label class="block text-xs font-medium text-slate-400 uppercase">Monthly Income (₹)</label>
                        <input type="number" id="monthly_income" min="2000" max="200000" value="28000" required placeholder="₹2,000 - ₹2,00,000" class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                    </div>

                    <div class="grid grid-cols-2 gap-4">
                        <div>
                            <label class="block text-xs font-medium text-slate-400 uppercase">Tenure (Years)</label>
                            <input type="number" id="years_at_company" min="0" value="1" required class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                        </div>
                        <div>
                            <label class="block text-xs font-medium text-slate-400 uppercase">Tenure (Months)</label>
                            <input type="number" id="months_at_company" min="0" max="11" value="4" required class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                        </div>
                    </div>

                    <div>
                        <label class="block text-xs font-medium text-slate-400 uppercase">Overtime Requirements</label>
                        <select id="overtime" class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                            <option value="1" selected>Yes (Frequent Overtime)</option>
                            <option value="0">No (Standard Hours)</option>
                        </select>
                    </div>

                    <div class="grid grid-cols-2 gap-4">
                        <div>
                            <label class="block text-xs font-medium text-slate-400 uppercase">Job Satisfaction</label>
                            <select id="job_satisfaction" class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                                <option value="1">1 - Low</option>
                                <option value="2" selected>2 - Medium</option>
                                <option value="3">3 - High</option>
                                <option value="4">4 - Very High</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-xs font-medium text-slate-400 uppercase">Work-Life Balance</label>
                            <select id="work_life_balance" class="w-full mt-1 p-2.5 bg-slate-700 border border-slate-600 rounded-lg text-white outline-none">
                                <option value="1">1 - Poor</option>
                                <option value="2" selected>2 - Fair</option>
                                <option value="3">3 - Good</option>
                                <option value="4">4 - Excellent</option>
                            </select>
                        </div>
                    </div>

                    <button type="submit" class="w-full py-3 mt-4 bg-indigo-600 hover:bg-indigo-500 text-white font-bold rounded-lg transition duration-200 shadow-md">
                        Analyze Attrition Risk
                    </button>
                </form>
            </div>

            <!-- Results Card -->
            <div class="bg-slate-800 p-6 rounded-xl border border-slate-700 shadow-xl flex flex-col justify-between">
                <div>
                    <div class="flex justify-between items-center mb-4">
                        <h2 class="text-xl font-semibold text-white">AI Risk Evaluation</h2>
                        <button id="downloadBtn" onclick="downloadPDF()" class="hidden bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold py-2 px-3 rounded shadow transition">
                            📄 Download PDF Report
                        </button>
                    </div>
                    
                    <div id="resultsContainer" class="hidden space-y-4">
                        <div class="text-center p-4 bg-slate-900 rounded-lg border border-slate-700">
                            <span id="riskBadge" class="px-3 py-1 text-xs font-bold rounded-full uppercase"></span>
                            <div id="probabilityText" class="text-5xl font-extrabold mt-2 text-white">0%</div>
                            <p class="text-xs text-slate-400 mt-1">Predicted Attrition Probability</p>
                        </div>

                        <div>
                            <h3 class="text-xs font-bold text-red-400 mb-1 uppercase tracking-wider">Identified Risk Drivers:</h3>
                            <ul id="driversList" class="list-disc list-inside text-xs text-slate-300 space-y-1"></ul>
                        </div>

                        <div class="p-4 bg-indigo-900/30 border border-indigo-700/50 rounded-lg">
                            <h3 class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wider">AI Prescriptive Action Plan (3-4 Points):</h3>
                            <ul id="actionsList" class="list-disc list-inside text-xs text-slate-300 space-y-1.5"></ul>
                        </div>
                    </div>

                    <div id="placeholder" class="text-center py-20 text-slate-500">
                        Submit employee data on the left to generate real-time AI risk analysis and download an official report.
                    </div>

                    <!-- Loading state shown while the backend is processing -->
                    <div id="loadingState" class="hidden text-center py-16" role="status" aria-live="polite">
                        <div class="relative mx-auto w-20 h-20">
                            <div class="absolute inset-0 rounded-full border-4 border-slate-700"></div>
                            <div class="absolute inset-0 rounded-full border-4 border-transparent border-t-indigo-400 animate-spin"></div>
                            <div class="absolute inset-3 rounded-full bg-indigo-500/20 animate-pulse"></div>
                        </div>
                        <p id="loadingMessage" class="mt-6 text-sm font-semibold text-indigo-300 transition-opacity duration-300">Analyzing employee profile...</p>
                        <div class="mx-auto mt-4 h-1.5 w-48 overflow-hidden rounded-full bg-slate-700">
                            <div class="h-full w-1/2 rounded-full bg-indigo-500 animate-loadbar"></div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- PDF CERTIFICATE TEMPLATE -->
    <!-- Parked off-screen but still rendered, so html2pdf can measure its width (display:none / detached nodes give a blank PDF) -->
    <div id="pdfOffscreen" aria-hidden="true" style="position: absolute; left: -10000px; top: 0; width: 800px; pointer-events: none;">
    <div id="pdfCaptureWrapper" style="width: 800px; background-color: #ffffff; color: #0f172a; font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;">
        <div style="border: 10px solid #1e293b; padding: 30px; border-radius: 8px; background: #ffffff;">
            <div style="border: 2px solid #cbd5e1; padding: 25px; border-radius: 6px; position: relative;">
                
                <!-- PDF Title -->
                <div style="text-align: center; border-bottom: 2px solid #e2e8f0; padding-bottom: 15px; margin-bottom: 20px;">
                    <h1 style="font-size: 26px; font-weight: 800; color: #1e293b; text-transform: uppercase; letter-spacing: 2px; margin: 0;">TalentPulse AI</h1>
                    <p style="font-size: 13px; color: #64748b; margin-top: 4px; text-transform: uppercase; letter-spacing: 1px;">Workforce Retention & Attrition Evaluation Certificate</p>
                </div>

                <!-- 2-Column Overview -->
                <table style="width: 100%; margin-bottom: 20px; border-collapse: collapse;">
                    <tr>
                        <td style="width: 55%; vertical-align: top; padding-right: 15px;">
                            <h3 style="font-size: 12px; font-weight: 700; color: #475569; text-transform: uppercase; border-bottom: 1px solid #e2e8f0; padding-bottom: 4px; margin-bottom: 8px;">Employee Profile Details</h3>
                            <table style="width: 100%; font-size: 13px; color: #334155; line-height: 1.6;">
                                <tr><td><strong>Age:</strong></td><td id="pdfAge">-</td></tr>
                                <tr><td><strong>Monthly Income:</strong></td><td id="pdfIncome">-</td></tr>
                                <tr><td><strong>Tenure:</strong></td><td id="pdfTenure">-</td></tr>
                                <tr><td><strong>Overtime Required:</strong></td><td id="pdfOvertime">-</td></tr>
                                <tr><td><strong>Job Satisfaction:</strong></td><td id="pdfJobSat">-</td></tr>
                                <tr><td><strong>Work-Life Balance:</strong></td><td id="pdfWlb">-</td></tr>
                            </table>
                        </td>
                        <td style="width: 45%; vertical-align: top; text-align: center; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 15px;">
                            <h3 style="font-size: 12px; font-weight: 700; color: #475569; text-transform: uppercase; margin: 0 0 6px 0;">Risk Assessment</h3>
                            <div id="pdfRiskLevel" style="font-size: 16px; font-weight: 800; color: #0f172a; margin-bottom: 6px;">-</div>
                            <div id="pdfProb" style="font-size: 38px; font-weight: 900; color: #4f46e5; margin: 0;">0%</div>
                            <div style="font-size: 11px; color: #64748b; text-transform: uppercase; font-weight: 600; margin-top: 4px;">Attrition Probability</div>
                        </td>
                    </tr>
                </table>

                <!-- Risk Drivers -->
                <div style="margin-bottom: 16px;">
                    <h3 style="font-size: 12px; font-weight: 700; color: #dc2626; text-transform: uppercase; border-bottom: 1px solid #fee2e2; padding-bottom: 4px; margin-bottom: 8px;">Identified Risk Drivers</h3>
                    <ul id="pdfDrivers" style="font-size: 12px; color: #334155; margin: 0; padding-left: 20px; line-height: 1.5;"></ul>
                </div>

                <!-- Prescriptive Plan -->
                <div style="background: #f5f3ff; border: 1px solid #ddd6fe; border-radius: 6px; padding: 12px 16px; margin-bottom: 25px;">
                    <h3 style="font-size: 12px; font-weight: 700; color: #4338ca; text-transform: uppercase; border-bottom: 1px solid #c7d2fe; padding-bottom: 4px; margin-bottom: 8px;">AI Prescriptive Action Plan (Recommendations)</h3>
                    <ul id="pdfActions" style="font-size: 12px; color: #1e1b4b; margin: 0; padding-left: 20px; line-height: 1.6;"></ul>
                </div>

                <!-- Footer -->
                <table style="width: 100%; border-top: 1px solid #e2e8f0; padding-top: 10px; font-size: 11px; color: #94a3b8;">
                    <tr>
                        <td>Generated by <strong>TalentPulse AI Analytics Engine</strong></td>
                        <td style="text-align: right;">Evaluation Date: <span id="pdfDate"></span></td>
                    </tr>
                </table>

            </div>
        </div>
    </div>
    </div>

    <script>
        document.getElementById('predictionForm').addEventListener('submit', async (e) => {
            e.preventDefault();

            const age = parseInt(document.getElementById('age').value);
            const income = parseFloat(document.getElementById('monthly_income').value);
            const years = parseInt(document.getElementById('years_at_company').value);
            const months = parseInt(document.getElementById('months_at_company').value);
            const overtime = parseInt(document.getElementById('overtime').value);
            const jobSat = parseInt(document.getElementById('job_satisfaction').value);
            const wlb = parseInt(document.getElementById('work_life_balance').value);

            const payload = {
                age: age,
                monthly_income: income,
                years_at_company: years,
                months_at_company: months,
                overtime: overtime,
                job_satisfaction: jobSat,
                work_life_balance: wlb
            };

            const submitBtn = e.target.querySelector('button[type="submit"]');
            const placeholder = document.getElementById('placeholder');
            const resultsContainer = document.getElementById('resultsContainer');
            const downloadBtn = document.getElementById('downloadBtn');
            const loadingState = document.getElementById('loadingState');
            const loadingMessage = document.getElementById('loadingMessage');

            // Remember what was on screen so it can be restored if the request fails
            const hadResults = !resultsContainer.classList.contains('hidden');

            // Start loading animation
            submitBtn.disabled = true;
            submitBtn.classList.add('opacity-70', 'cursor-not-allowed');
            submitBtn.innerHTML = '<span class="inline-flex items-center justify-center gap-2"><svg class="animate-spin h-5 w-5 text-white" viewBox="0 0 24 24" fill="none"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"></path></svg>Analyzing...</span>';
            placeholder.classList.add('hidden');
            resultsContainer.classList.add('hidden');
            downloadBtn.classList.add('hidden');
            loadingState.classList.remove('hidden');

            const messages = [
                'Analyzing employee profile...',
                'Evaluating risk factors...',
                'Calculating attrition probability...',
                'Building retention action plan...'
            ];
            let msgIndex = 0;
            loadingMessage.innerText = messages[0];
            const msgTimer = setInterval(() => {
                msgIndex = (msgIndex + 1) % messages.length;
                loadingMessage.innerText = messages[msgIndex];
            }, 900);

            // Keep the animation on screen for at least 700ms so fast responses don't flicker
            const minDelay = new Promise(resolve => setTimeout(resolve, 700));
            let succeeded = false;

            try {
                const res = await fetch('/api/predict', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });

                if (!res.ok) {
                    throw new Error('Server returned ' + res.status);
                }
                const data = await res.json();
                await minDelay;
                succeeded = true;

                // UI Visibility Updates
                placeholder.classList.add('hidden');
                resultsContainer.classList.remove('hidden');
                downloadBtn.classList.remove('hidden');

                // Metric Card Updates
                document.getElementById('probabilityText').innerText = data.probability_percent + '%';
                const badge = document.getElementById('riskBadge');
                badge.innerText = data.risk_level + ' - ' + data.attrition_risk;

                if (data.risk_level === 'CRITICAL' || data.risk_level === 'WARNING') {
                    badge.className = "px-3 py-1 text-xs font-bold rounded-full bg-red-900/60 text-red-300 border border-red-700 uppercase";
                } else {
                    badge.className = "px-3 py-1 text-xs font-bold rounded-full bg-emerald-900/60 text-emerald-300 border border-emerald-700 uppercase";
                }

                // Populate Drivers
                const driversList = document.getElementById('driversList');
                driversList.innerHTML = '';
                data.key_risk_drivers.forEach(driver => {
                    const li = document.createElement('li');
                    li.textContent = driver;
                    driversList.appendChild(li);
                });

                // Populate AI Actions
                const actionsList = document.getElementById('actionsList');
                actionsList.innerHTML = '';
                data.recommended_actions.forEach(action => {
                    const li = document.createElement('li');
                    li.textContent = action;
                    actionsList.appendChild(li);
                });

                // Populate All PDF Certificate Fields
                document.getElementById('pdfAge').innerText = age + ' Years';
                document.getElementById('pdfIncome').innerText = '₹' + income.toLocaleString('en-IN') + ' / month';
                document.getElementById('pdfTenure').innerText = years + ' Years, ' + months + ' Months';
                document.getElementById('pdfOvertime').innerText = overtime === 1 ? 'Yes (Frequent)' : 'No (Standard)';
                document.getElementById('pdfJobSat').innerText = jobSat + ' / 4';
                document.getElementById('pdfWlb').innerText = wlb + ' / 4';
                
                document.getElementById('pdfRiskLevel').innerText = data.risk_level + ' - ' + data.attrition_risk;
                document.getElementById('pdfProb').innerText = data.probability_percent + '%';
                
                document.getElementById('pdfDrivers').innerHTML = driversList.innerHTML;
                document.getElementById('pdfActions').innerHTML = actionsList.innerHTML;
                document.getElementById('pdfDate').innerText = new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });

            } catch (err) {
                console.error(err);
                alert('Error connecting to predictive engine. Please check your inputs and try again.');
            } finally {
                // Stop loading animation and restore the button
                clearInterval(msgTimer);
                loadingState.classList.add('hidden');
                if (!succeeded) {
                    // Put back whatever was visible before the failed request
                    if (hadResults) {
                        resultsContainer.classList.remove('hidden');
                        downloadBtn.classList.remove('hidden');
                    } else {
                        placeholder.classList.remove('hidden');
                    }
                }
                submitBtn.disabled = false;
                submitBtn.classList.remove('opacity-70', 'cursor-not-allowed');
                submitBtn.innerText = 'Analyze Attrition Risk';
            }
        });

        // PDF generation. The template lives in the DOM (off-screen) so html2pdf can measure it.
        // A detached clone has clientWidth = 0, which made the old version produce a blank PDF.
        function downloadPDF() {
            const element = document.getElementById('pdfCaptureWrapper');
            const btn = document.getElementById('downloadBtn');

            // html2canvas captures from the scroll position; reset it so nothing is cut off
            window.scrollTo(0, 0);

            const opt = {
                margin:       0.3,
                filename:     'TalentPulse_Attrition_Evaluation.pdf',
                image:        { type: 'jpeg', quality: 0.98 },
                html2canvas:  { scale: 2, useCORS: true, backgroundColor: '#ffffff', scrollX: 0, scrollY: 0, windowWidth: 1200 },
                jsPDF:        { unit: 'in', format: 'a4', orientation: 'portrait' },
                pagebreak:    { mode: ['avoid-all'] }
            };

            btn.disabled = true;
            html2pdf().set(opt).from(element).save()
                .catch(err => {
                    console.error(err);
                    alert('Could not generate the PDF. Please try again.');
                })
                .finally(() => { btn.disabled = false; });
        }
    </script>
</body>
</html>
