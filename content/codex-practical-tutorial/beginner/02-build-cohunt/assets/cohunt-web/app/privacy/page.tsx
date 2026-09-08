export default function PrivacyPage() {
  return (
    <article className="max-w-2xl space-y-4 text-lg leading-8">
      <h1 className="font-display text-4xl">隐私</h1>
      <p>材料只用于这一次分析。不建账号，不存历史报告，不把内容用来训练你们自己的模型。</p>
      <p>请求发到本站服务端，再由服务端调用你配置的模型接口。密钥只放在服务器环境变量里。</p>
      <p>公开演示若使用共享密钥，请不要粘贴身份证、密钥、未公开合同或他人隐私。</p>
    </article>
  );
}
