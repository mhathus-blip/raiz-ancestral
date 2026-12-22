/* Cloudflare Cron Trigger: a cada 6h, sem abrir o painel.
 * Nenhuma credencial no repositório. RAIZ_GARIMPO_CRON_TOKEN é segredo Worker.
 */
export default {
 async scheduled(controller,env,ctx){
  ctx.waitUntil((async()=>{
   if(!env.RAIZ_GARIMPO_CRON_TOKEN)return;
   try{
    const result=await fetch("https://raiz-ancestral.pages.dev/api/cron-garimpo",{
     method:"POST",
     headers:{"Content-Type":"application/json","Authorization":"Bearer "+env.RAIZ_GARIMPO_CRON_TOKEN},
     body:JSON.stringify({scheduled_at:controller.scheduledTime}),
     signal:AbortSignal.timeout(110000)
    });
    const data=await result.json().catch(()=>null);
    if(!result.ok||(!data?.ok&&!data?.duplicada)){
     console.warn("Raiz Ancestral: execução agendada com falha. HTTP",result.status,"situação",data?.situacao||"indefinida","detalhe",String(data?.erro||data?.diagnostico||"").slice(0,120));
    }
   }catch{console.warn("Raiz Ancestral: falha de comunicação na execução agendada")}
  })());
 },
 async fetch(){return new Response("Not Found",{status:404})}
};
