import discord
from discord.ext import commands
from utils.cv2_compat import embed_to_view, embeds_to_view

class QR(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(
        name="qr",
        aliases=["qrcode"],
        help="Sends a QR code image.",
        with_app_command=True
    )
    @commands.has_permissions(administrator=True)
    @commands.cooldown(1, 5, commands.BucketType.user)
    async def qr(self, ctx):
        embed = discord.Embed(
            title="Payment Platform",
            description="Here's you can pay UPI With Below QR",
            color=discord.Color.blurple()
        )
        embed.set_image(
            url="https://cdn.discordapp.com/attachments/1489945683380408381/1565977665876398110/rmh5d83.png?ex=6b35f7da&is=6b34a65a&hm=2663d565b6fcd0b3fba5af5f207a02dc66e58bfe84441b5e5af65013a473799b&animated=true"
        )
        await ctx.reply(view=embed_to_view(embed))

    @qr.error
    async def qr_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.reply("❌ You must be an **administrator** to use this command.")
        elif isinstance(error, commands.CommandOnCooldown):
            await ctx.reply(f"⏳ You're on cooldown. Try again in `{round(error.retry_after, 1)}s`.")
        else:
            await ctx.reply(f"⚠️ An error occurred: `{str(error)}`")

# Required for bot.load_extension()
async def setup(bot):
    await bot.add_cog(QR(bot))
